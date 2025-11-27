from rest_framework import serializers
from datetime import datetime

class SupplierEvaluationSerializer(serializers.Serializer):
    evaluation_date = serializers.DateField(format="%Y-%m-%d")
    status = serializers.ChoiceField(choices=["Pending", "Approved", "Rejected"])

    def validate_evaluation_date(self, value):
        if value > datetime.now().date():
            raise serializers.ValidationError("Evaluation date cannot be in the future.")
        return value

    def validate_status(self, value):
        if value not in ["Pending", "Approved", "Rejected"]:
            raise serializers.ValidationError("Invalid status value.")
        return value

    def to_representation(self, instance):
        return {
            "evaluation_date": instance["evaluation_date"].strftime("%Y-%m-%d"),
            "status": instance["status"]
        }

    def to_csv(self, instance):
        return f"{instance['evaluation_date'].strftime('%Y-%m-%d')},{instance['status']}"