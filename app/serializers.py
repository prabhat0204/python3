from rest_framework import serializers
from .models import Schedule, Task, Supplier, Note, Project, Budget, Notification, Workspace, UserWorkspace
from django.utils import timezone
from django.contrib.auth.models import User

class ScheduleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Schedule
        fields = ['title', 'start_time', 'end_time', 'user']

    def validate_start_time(self, value):
        if value >= self.initial_data['end_time']:
            raise serializers.ValidationError("start_time must be before end_time.")
        return value

    def validate_user(self, value):
        if not User.objects.filter(id=value).exists():
            raise serializers.ValidationError("User does not exist.")
        return value

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ['task_id', 'title', 'description', 'due_date', 'estimated_hours']

    def validate_due_date(self, value):
        if value < timezone.now():
            raise serializers.ValidationError("Due date cannot be in the past.")
        return value

    def validate(self, attrs):
        if attrs['estimated_hours'] <= 0:
            raise serializers.ValidationError("Estimated hours must be a positive number.")
        if not Task.objects.filter(id=attrs['task_id']).exists():
            raise serializers.ValidationError("Task ID does not exist.")
        return attrs

    def create(self, validated_data):
        task = Task.objects.create(**validated_data)
        return task

class SupplierSerializer(serializers.ModelSerializer):
    class Meta:
        model = Supplier
        fields = ['name', 'address', 'contact_info']

    def validate_address(self, value):
        if not self.is_valid_address(value):
            raise serializers.ValidationError("Address format is invalid.")
        return value

    def is_valid_address(self, address):
        return True

class NoteSerializer(serializers.ModelSerializer):
    files = serializers.FileField(required=False)

    class Meta:
        model = Note
        fields = ['title', 'content', 'files']

    def validate(self, attrs):
        if 'title' not in attrs or 'content' not in attrs:
            raise serializers.ValidationError("Title and content are required.")
        return attrs

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ['id', 'name', 'description', 'budget']

    def validate(self, attrs):
        return attrs

class BudgetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Budget
        fields = ['amount', 'currency_code']

    def validate(self, attrs):
        return attrs

class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = ['message', 'recipient', 'timestamp']

class WorkspaceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Workspace
        fields = ['name', 'description']

    def validate_name(self, value):
        if Workspace.objects.filter(name=value).exists():
            raise serializers.ValidationError("Workspace name must be unique.")
        return value

class UserWorkspaceSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserWorkspace
        fields = ['user_id', 'workspace_id']

    def validate(self, attrs):
        return attrs