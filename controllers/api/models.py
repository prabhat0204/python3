from django.db import models
from django.core.validators import EmailValidator, MinLengthValidator

class ClientUser(models.Model):
    name = models.CharField(max_length=255, validators=[MinLengthValidator(1)])
    email = models.EmailField(validators=[EmailValidator()])

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Client User'
        verbose_name_plural = 'Client Users'
        constraints = [
            models.UniqueConstraint(fields=['email'], name='unique_email')
        ]