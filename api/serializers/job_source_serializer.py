from rest_framework import serializers
from api.models import JobSource

class JobSourceSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobSource
        fields = ['id', 'name']

    def validate_name(self, value):
        if not value or value.strip() == "":
            raise serializers.ValidationError("This field is required and cannot be empty or whitespace.")
        return value

    def create(self, validated_data):
        if JobSource.objects.filter(name=validated_data['name']).exists():
            raise serializers.ValidationError("A job source with this name already exists.")
        return super().create(validated_data)