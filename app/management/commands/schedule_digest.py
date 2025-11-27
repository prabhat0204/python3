from django.core.management.base import BaseCommand
from django.utils import timezone
from myapp.notifications import digest

class Command(BaseCommand):
    help = 'Schedule daily digest emails at 4:00 AM'

    def handle(self, *args, **kwargs):
        now = timezone.now()
        if now.hour == 4 and now.minute == 0:
            digest()