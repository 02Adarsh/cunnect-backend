"""⭐ v96c: reconcile print documents with what ACTUALLY exists on
Cloudinary, then rename every problematic asset (non-ASCII names, names
with spaces/brackets/special chars — Cloudinary's CDN answers 401 for
those) to clean ASCII public_ids. The DB rows are updated to match and
every result is verified with a live HTTP 200 check.

Run on the VPS:
    /opt/venv/bin/python /opt/cunnect/manage.py fix_print_filenames
"""
import os
import re
import unicodedata

import requests
from cloudinary import Search, uploader
from django.core.management.base import BaseCommand
from django.utils.crypto import get_random_string

from myapp.models import PrintOrder

CLOUD = os.environ.get("CLOUDINARY_CLOUD_NAME", "")


def _head(url):
    try:
        return requests.head(url, timeout=15).status_code
    except Exception as exc:
        return f"ERR"


def _ascii_pid(pid, order_id):
    folder, base = pid.rsplit("/", 1)
    stem, ext = os.path.splitext(base)
    stem = (unicodedata.normalize("NFKD", stem)
            .encode("ascii", "ignore").decode())
    stem = (re.sub(r"[^A-Za-z0-9._-]+", "_", stem).strip("_")
            or f"print{order_id}")
    return (f"{folder}/{stem[:60]}_{get_random_string(4).lower()}"
            f"{ext or '.pdf'}")


class Command(BaseCommand):
    help = ("Find every print asset on Cloudinary, rename broken-name "
            "ones to clean ASCII and sync the DB rows.")

    def add_arguments(self, parser):
        parser.add_argument("--dry-run", action="store_true")

    def handle(self, *args, **options):
        dry = bool(options.get("dry_run"))
        if not CLOUD:
            self.stderr.write("CLOUDINARY_CLOUD_NAME not set")
            return

        # ---- A) inventory: every asset under the print folder --------
        inv = {}
        for rt in ("raw", "image"):
            try:
                res = (Search()
                       .expression(f'folder="cunnect/print_orders" '
                                   f'AND resource_type={rt}')
                       .max_results(100).execute())
            except Exception as exc:
                self.stderr.write(f"search {rt} ERR: {exc}")
                continue
            for a in res.get("resources") or []:
                inv[a["public_id"]] = rt
        self.stdout.write(f"== {len(inv)} print assets on Cloudinary ==")
        for pid in sorted(inv):
            rt = inv[pid]
            code = _head(f"https://res.cloudinary.com/{CLOUD}/{rt}"
                         f"/upload/{pid}")
            self.stdout.write(f"  [{code}] {rt}: {pid}")

        # ---- B) reconcile every order --------------------------------
        ok = fixed = missing = 0
        for o in (PrintOrder.objects.exclude(document="")
                  .order_by("id").iterator()):
            name = o.document.name
            rt = inv.get(name)
            how = "exact"
            if not rt:
                stem = name.split("/")[-1].rsplit(".", 1)[0]
                for pid, prt in inv.items():
                    if (pid.split("/")[-1].rsplit(".", 1)[0][:25]
                            == stem[:25]):
                        rt, name, how = prt, pid, "matched"
                        break
            if not rt:
                self.stdout.write(
                    f"order {o.id}: ASSET NOT FOUND for {name!r} — "
                    f"the upload never reached Cloudinary")
                missing += 1
                continue
            url = f"https://res.cloudinary.com/{CLOUD}/{rt}/upload/{name}"
            if _head(url) == 200 and name == name.encode(
                    "ascii", "ignore").decode() and name == o.document.name:
                self.stdout.write(f"order {o.id}: OK ({how}) 200")
                ok += 1
                continue
            new = _ascii_pid(name, o.id)
            if dry:
                self.stdout.write(f"order {o.id}: DRY {name!r} -> {new}")
                continue
            try:
                uploader.rename(name, new, resource_type=rt,
                                invalidate=True)
            except Exception as exc:
                self.stdout.write(f"order {o.id}: rename failed: {exc}")
                continue
            code = _head(f"https://res.cloudinary.com/{CLOUD}/{rt}"
                         f"/upload/{new}")
            self.stdout.write(f"order {o.id}: {name!r} -> {new} [{code}]")
            if code == 200:
                o.document = new
                o.save(update_fields=["document"])
                fixed += 1
            else:
                # put it back so nothing is lost
                try:
                    uploader.rename(new, name, resource_type=rt,
                                    invalidate=True)
                except Exception:
                    pass
        self.stdout.write(f"DONE ok={ok} renamed={fixed} missing={missing}")
