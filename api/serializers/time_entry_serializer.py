from marshmallow import Schema, fields, validate, ValidationError

class TimeEntrySerializer(Schema):
    entry_id = fields.Int(required=True, validate=validate.Range(min=1))
    user_id = fields.Int(required=True, validate=validate.Range(min=1))
    project_id = fields.Int(required=True, validate=validate.Range(min=1))
    hours_logged = fields.Float(required=True, validate=validate.Range(min=0))
    date_of_entry = fields.Date(required=True)
    status = fields.Str(required=True, validate=validate.OneOf(["pending", "approved", "rejected"]))

    @staticmethod
    def validate_entry(data):
        try:
            TimeEntrySerializer().load(data)
        except ValidationError as err:
            return err.messages
        return None