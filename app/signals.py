from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from django.contrib.auth.models import User

@receiver(post_save, sender=User)
def send_activation_email(sender, instance, created, **kwargs):
    if created:
        subject = 'Activate Your Account'
        message = f'Hi {instance.username},\n\nThank you for registering! Please activate your account by clicking the link below:\n\nhttp://example.com/activate/{instance.pk}\n\nBest regards,\nYour Team'
        from_email = 'no-reply@example.com'
        recipient_list = [instance.email]
        
        send_mail(subject, message, from_email, recipient_list)