"""⭐ v94: print-order documents auto-expire 48 hours after the order.

Run hourly from cron (see PROJECT_GUIDE):
    /opt/venv/bin/python /opt/cunnect/manage.py delete_old_print_files

The ORDER ROW survives (status, price, history stay) — only the uploaded
document file is wiped from storage (Cloudinary asset or local disk).
"""
from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from myapp.models import PrintOrder


class Command(BaseCommand):
    help = "Delete print-order document files older than 48 hours."

    def add_arguments(self, parser):
        parser.add_argument("--hours", type=int, default=48,
                            help="Age in hours (default 48).")

    def handle(self, *args, **options):
        hours = int(options.get("hours") or 48)
        cutoff = timezone.now() - timedelta(hours=hours)
        qs = (PrintOrder.objects
              .filter(created_at__lt=cutoff)
              .exclude(document=""))
        deleted = 0
        for order in qs.iterator():
            try:
                # storage.delete() removes the Cloudinary asset (or the
                # local file) via the active storage backend.
                order.document.delete(save=False)
            except Exception as exc:
                self.stderr.write(f"[print-cleanup] id={order.id}: {exc}")
            order.document = ""
            order.save(update_fields=["document"])
            deleted += 1
        if deleted:
            self.stdout.write(
                f"[print-cleanup] removed {deleted} documents "
                f"older than {hours}h")
