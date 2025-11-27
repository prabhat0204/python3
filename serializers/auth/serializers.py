from marshmallow import Schema, fields, validate, ValidationError

class UserSerializer(Schema):
    username = fields.String(required=True, validate=validate.Length(min=3, max=30))
    full_name = fields.String(required=True, validate=validate.Length(min=1, max=100))
    email = fields.Email(required=True)
    password = fields.String(required=True, validate=validate.Length(min=6))

    @staticmethod
    def validate_password(password):
        if not any(char.isdigit() for char in password):
            raise ValidationError('Password must contain at least one digit.')
        if not any(char.isalpha() for char in password):
            raise ValidationError('Password must contain at least one letter.')

    @classmethod
    def load(cls, data, **kwargs):
        cls.validate_password(data.get('password', ''))
        return super().load(data, **kwargs)