from rest_framework import serializers

class PasswordResetSerializer(serializers.Serializer):
    password = serializers.CharField(required=True)
    password_conf = serializers.CharField(required=True)

    def validate(self, data):
        if data['password'] != data['password_conf']:
            raise serializers.ValidationError("Passwords do not match.")
        if len(data['password']) < 8:
            raise serializers.ValidationError("Password must be at least 8 characters long.")
        # Additional complexity checks can be added here
        return data

class JobDataSerializer(serializers.Serializer):
    client_name = serializers.CharField(required=True)
    project_name = serializers.CharField(required=True)
    project_leader = serializers.CharField(required=True)
    budget_version = serializers.CharField(required=True)

    def validate_budget_version(self, value):
        # Custom validation logic for budget version can be added here
        return value