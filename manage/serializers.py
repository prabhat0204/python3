from rest_framework import serializers
from .models import Budget, ProjectStage, BudgetChangeRequest

class BudgetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Budget
        fields = ['id', 'name', 'amount', 'created_at', 'updated_at']

    def validate(self, data):
        if 'name' not in data or not data['name']:
            raise serializers.ValidationError("Name is required.")
        if 'amount' not in data or data['amount'] <= 0:
            raise serializers.ValidationError("Amount must be greater than zero.")
        return data

class ProjectStageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectStage
        fields = ['id', 'stage_name', 'budget', 'start_date', 'end_date']

    def validate(self, data):
        if 'stage_name' not in data or not data['stage_name']:
            raise serializers.ValidationError("Stage name is required.")
        if 'budget' not in data or data['budget'] <= 0:
            raise serializers.ValidationError("Budget must be greater than zero.")
        return data

class BudgetChangeRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = BudgetChangeRequest
        fields = ['id', 'budget', 'requested_change', 'reason', 'status']

    def validate(self, data):
        if 'requested_change' not in data or data['requested_change'] <= 0:
            raise serializers.ValidationError("Requested change must be greater than zero.")
        if 'reason' not in data or not data['reason']:
            raise serializers.ValidationError("Reason is required.")
        return data