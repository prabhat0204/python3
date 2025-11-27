from django.core.management.base import BaseCommand
from django.utils import timezone
from myapp.models import Budget
from myapp.notifications import notify_stakeholders

class Command(BaseCommand):
    help = 'Monitor budget statuses and notify stakeholders'

    def handle(self, *args, **kwargs):
        current_date = timezone.now().date()
        budgets = Budget.objects.filter(end_date__gte=current_date)

        for budget in budgets:
            if budget.is_over_budget():
                notify_stakeholders(budget)
        
        self.stdout.write(self.style.SUCCESS('Successfully monitored budget statuses'))