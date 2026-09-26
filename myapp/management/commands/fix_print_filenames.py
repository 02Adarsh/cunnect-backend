"""⭐ v96b: one-time repair for print documents with non-ASCII names.

Cloudinary's CDN answers 401 for non-ASCII public_ids — orders uploaded
with Hindi/Unicode filenames can never be opened by the vendor. This
command renames each such asset on Cloudinary (Admin API) and updates
the DB row to match. ASCII-named orders are left untouched.

Run once on the VPS:
    /opt/venv/bin/python /opt/cunnect/manage.py fix_print_filenames
"""
import os
import re
import unicodedata

import cloudinary
from django.core.management.base import BaseCommand
from django.utils.crypto import get_random_string

from myapp.models import PrintOrder


class Command(BaseCommand):
    help = "Rename non-ASCII print documents on Cloudinary (+ DB rows)."

    def add_arguments(self, parser):
        parser.add_argument("--dry-run", action="store_true",
                            help="Only show what would be renamed.")

    def handle(self, *args, **options):
        dry = bool(options.get("dry_run"))
        fixed = skipped = 0
        for order in PrintOrder.objects.exclude(document="").iterator():
            name = order.document.name
            if name.isascii():
                continue
            folder = "/".join(name.split("/")[:-1])
            stem, ext = os.path.splitext(name.split("/")[-1])
            stem = (unicodedata.normalize("NFKD", stem)
                    .encode("ascii", "ignore").decode())
            stem = (re.sub(r"[^A-Za-z0-9._-]+", "_", stem).strip("_")
                    or f"print_order_{order.id}")
            new_pid = (f"{folder}/{stem[:70]}_"
                       f"{get_random_string(5).lower()}{ext or '.pdf'}")
            if dry:
                self.stdout.write(f"[fix-print] id={order.id} DRY: "
                                  f"{name!r} -> {new_pid}")
                continue
            try:
                res = cloudinary.uploader.rename(
                    name, new_pid, resource_type="raw", invalidate=True)
            except Exception as exc:
                self.stderr.write(f"[fix-print] id={order.id} "
                                  f"rename failed: {exc}")
                skipped += 1
                continue
            if res and (res.get("public_id") or res.get("result") == "ok"):
                order.document = new_pid
                order.save(update_fields=["document"])
                fixed += 1
                self.stdout.write(f"[fix-print] id={order.id}: -> {new_pid}")
            else:
                skipped += 1
                self.stderr.write(f"[fix-print] id={order.id} "
                                  f"unexpected response: {res}")
        self.stdout.write(f"[fix-print] done. renamed={fixed} "
                          f"skipped={skipped}")
