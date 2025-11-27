from marshmallow import Schema, fields, validates, ValidationError

class ProjectAreaSerializer(Schema):
    name = fields.String(required=True)
    description = fields.String(required=False)
    project_area_id = fields.Integer(required=True)
    project_id = fields.Integer(required=True)
    budget_notes = fields.String(required=False)
    budget_value = fields.Float(required=True)
    task_title = fields.String(required=True)
    estimated_hours = fields.Float(required=True)

    @validates('budget_value')
    def validate_budget_value(self, value):
        if value < 0:
            raise ValidationError('Budget value must be non-negative.')

    @validates('estimated_hours')
    def validate_estimated_hours(self, value):
        if value < 0:
            raise ValidationError('Estimated hours must be non-negative.')