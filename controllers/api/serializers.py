from rest_framework import serializers
from .models import ClientUser

class ClientUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = ClientUser
        fields = ['name', 'email']

    def validate_name(self, value):
        if not value:
            raise serializers.ValidationError("Name field cannot be empty.")
        return value

    def validate_email(self, value):
        if not value:
            raise serializers.ValidationError("Email field cannot be empty.")
        if not serializers.EmailField().run_validation(value):
            raise serializers.ValidationError("Enter a valid email address.")
        return value