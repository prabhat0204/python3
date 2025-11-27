from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    def set_new_password(self, new_password: str):
        self.set_password(new_password)
        self.save()

class Job(models.Model):
    client_name = models.CharField(max_length=255)
    project_name = models.CharField(max_length=255)
    project_leader = models.ForeignKey(User, on_delete=models.CASCADE)
    budget_version = models.DecimalField(max_digits=10, decimal_places=2)