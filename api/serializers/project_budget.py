from rest_framework import serializers
from myapp.models import ProjectBudget

class ProjectBudgetSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectBudget
        fields = ['budget_notes', 'budget_value']

    def validate_budget_value(self, value):
        if value < 0:
            raise serializers.ValidationError("Budget value must be non-negative.")
        return value