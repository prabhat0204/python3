from rest_framework import serializers
from .models import Expense, Category

class ExpenseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Expense
        fields = ['amount', 'description', 'date', 'category']

    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError("Amount must be a positive number.")
        return value

    def validate_description(self, value):
        if not value:
            raise serializers.ValidationError("Description cannot be empty.")
        if len(value) > 255:
            raise serializers.ValidationError("Description cannot exceed 255 characters.")
        return value

    def validate_date(self, value):
        # Assuming date is in 'YYYY-MM-DD' format
        try:
            from datetime import datetime
            datetime.strptime(value, '%Y-%m-%d')
        except ValueError:
            raise serializers.ValidationError("Date must be in YYYY-MM-DD format.")
        return value

    def validate_category(self, value):
        if not Category.objects.filter(id=value).exists():
            raise serializers.ValidationError("Category does not exist.")
        return value