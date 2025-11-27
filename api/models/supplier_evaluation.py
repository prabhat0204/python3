from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone

class SupplierEvaluation(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]

    evaluation_date = models.DateField(default=timezone.now)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    supplier_id = models.IntegerField()

    class Meta:
        db_table = 'supplier_evaluations'
        ordering = ['-evaluation_date']

    def clean(self):
        if self.evaluation_date > timezone.now().date():
            raise ValidationError('Evaluation date cannot be in the future.')

    def __str__(self):
        return f'Supplier Evaluation {self.id} - {self.status}'

    @classmethod
    def get_filtered_evaluations(cls, status=None, start_date=None, end_date=None):
        evaluations = cls.objects.all()
        if status:
            evaluations = evaluations.filter(status=status)
        if start_date:
            evaluations = evaluations.filter(evaluation_date__gte=start_date)
        if end_date:
            evaluations = evaluations.filter(evaluation_date__lte=end_date)
        return evaluations