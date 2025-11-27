from rest_framework import serializers

class ProjectSettingsSerializer(serializers.Serializer):
    project_name = serializers.CharField(required=True, max_length=255, error_messages={
        'required': 'Project name is required.',
        'max_length': 'Project name cannot exceed 255 characters.'
    })
    project_description = serializers.CharField(required=False, allow_blank=True, max_length=500, error_messages={
        'max_length': 'Project description cannot exceed 500 characters.'
    })
    project_email = serializers.EmailField(required=True, error_messages={
        'required': 'Email is required.',
        'invalid': 'Enter a valid email address.'
    })
    start_date = serializers.DateField(required=True, error_messages={
        'required': 'Start date is required.'
    })
    end_date = serializers.DateField(required=False, allow_null=True, error_messages={
        'invalid': 'Enter a valid date.'
    })

    def validate(self, attrs):
        if 'end_date' in attrs and attrs['end_date'] and attrs['end_date'] < attrs['start_date']:
            raise serializers.ValidationError("End date cannot be earlier than start date.")
        return attrs