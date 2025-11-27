from rest_framework import serializers
from .models import ApiKey, Budget, Project, ProjectArea, PSR, User, ProjectStatusReport, ProjectStage, BudgetStatistics

class ApiKeySerializer(serializers.ModelSerializer):
    class Meta:
        model = ApiKey
        fields = ['access_level', 'limits']

    def validate_access_level(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError("Access level must be between 1 and 5.")
        return value

    def validate_limits(self, value):
        if value < 0:
            raise serializers.ValidationError("Limits must be a non-negative value.")
        return value

class BudgetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Budget
        fields = ['name', 'start_date', 'end_date']

    def validate(self, data):
        if not data.get('name'):
            raise serializers.ValidationError("Name is required.")
        if not data.get('start_date') or not data.get('end_date'):
            raise serializers.ValidationError("Start date and end date are required.")
        return data

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ['name', 'description', 'job_source', 'job_initiator', 'job_author', 'job_studio', 'client_id']

    def validate(self, data):
        required_fields = ['name', 'description', 'job_source', 'job_initiator', 'job_author', 'job_studio', 'client_id']
        for field in required_fields:
            if not data.get(field):
                raise serializers.ValidationError(f"{field} is required.")
        return data

class ProjectAreaSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectArea
        fields = ['id', 'name', 'status', 'total_hours_spent']

class PSRSerializer(serializers.ModelSerializer):
    class Meta:
        model = PSR
        fields = ['project_id', 'start_date', 'end_date']

    def validate(self, data):
        if data['start_date'] >= data['end_date']:
            raise serializers.ValidationError("Start date must be before end date.")
        return data

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['user_id', 'fullname', 'avatar_url']

    def validate(self, data):
        if not data.get('user_id'):
            raise serializers.ValidationError("User ID is required.")
        return data

class ProjectStatusReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectStatusReport
        fields = '__all__'

    def validate(self, data):
        if not data.get('submission_date'):
            raise serializers.ValidationError("Submission date is required.")
        return data

class ProjectStageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectStage
        fields = ['name', 'description']

    def validate(self, data):
        if not data.get('name') or not data.get('description'):
            raise serializers.ValidationError("Both name and description are required.")
        return data

class BudgetStatisticsSerializer(serializers.ModelSerializer):
    class Meta:
        model = BudgetStatistics
        fields = ['project_id', 'budget_amount', 'time_period']

    def validate(self, data):
        if not isinstance(data.get('budget_amount'), (int, float)):
            raise serializers.ValidationError("Budget amount must be numeric.")
        return data