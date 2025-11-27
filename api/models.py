from django.db import models
import uuid
from django.utils import timezone

class ApiKey(models.Model):
    key = models.CharField(max_length=255, unique=True, db_index=True)
    access_level = models.IntegerField(default=1)
    limits = models.IntegerField(default=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    @staticmethod
    def generate_unique_key():
        return str(uuid.uuid4())

class User(models.Model):
    user_id = models.IntegerField()
    fullname = models.CharField(max_length=255)
    avatar_url = models.URLField()
    email = models.EmailField()

class Project(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    description = models.TextField()
    user = models.ForeignKey(User, on_delete=models.CASCADE)

class Budget(models.Model):
    name = models.CharField(max_length=255)
    start_date = models.DateField()
    end_date = models.DateField()

class ProjectStage(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()

class JobRate(models.Model):
    job_type = models.CharField(max_length=255)
    rate = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=50)

class Task(models.Model):
    id = models.AutoField(primary_key=True)
    task_identifier = models.CharField(max_length=255)
    metadata = models.JSONField()

class ProjectArea(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    status = models.CharField(max_length=50)
    total_hours_spent = models.IntegerField()

class ClosedProjectArea(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    status = models.CharField(max_length=50)
    total_hours_spent = models.IntegerField()

class TimeEntry(models.Model):
    id = models.AutoField(primary_key=True)
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    hours_spent = models.DecimalField(max_digits=10, decimal_places=2)
    entry_date = models.DateField()