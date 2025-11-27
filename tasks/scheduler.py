from django_celery_beat.models import PeriodicTask, IntervalSchedule
from django.utils import timezone
from django.core.mail import send_mail
from django.conf import settings
from myapp.models import User, ProjectArea
from django.db.models import Sum
import json

def schedule_daily_digest_emails():
    schedule, created = IntervalSchedule.objects.get_or_create(
        every=1,
        period=IntervalSchedule.DAYS,
    )
    
    task = PeriodicTask.objects.create(
        interval=schedule,
        name='Daily Digest Emails',
        task='myapp.tasks.send_daily_digest_emails',
        args=json.dumps([]),
    )

def send_daily_digest_emails():
    clients = User.objects.filter(is_client=True)
    for client in clients:
        send_mail(
            'Daily Digest',
            'Here is your daily digest.',
            settings.DEFAULT_FROM_EMAIL,
            [client.email],
            fail_silently=False,
        )

def monitor_project_area_budgets():
    project_areas = ProjectArea.objects.all()
    for area in project_areas:
        total_usage = area.expenses.aggregate(Sum('amount'))['amount__sum'] or 0
        if total_usage > area.budget_threshold:
            notify_stakeholders(area)

def notify_stakeholders(area):
    stakeholders = area.stakeholders.all()
    for stakeholder in stakeholders:
        send_mail(
            'Budget Alert',
            f'The budget for {area.name} has exceeded the defined threshold.',
            settings.DEFAULT_FROM_EMAIL,
            [stakeholder.email],
            fail_silently=False,
        )

def cancel_scheduled_task(task_name):
    try:
        task = PeriodicTask.objects.get(name=task_name)
        task.delete()
    except PeriodicTask.DoesNotExist:
        pass

def execute_scheduled_task(task_name):
    from celery import shared_task
    if task_name == 'myapp.tasks.send_daily_digest_emails':
        send_daily_digest_emails()
    elif task_name == 'myapp.tasks.monitor_project_area_budgets':
        monitor_project_area_budgets()