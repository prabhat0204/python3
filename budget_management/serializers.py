from marshmallow import Schema, fields, validate, post_load
from typing import List, Dict, Any
from .models import UserProjectRole, Budget, Project, Client

class UserProjectRoleSerializer(Schema):
    user_id = fields.Int(required=True, validate=validate.Range(min=1))
    project_id = fields.Int(required=True, validate=validate.Range(min=1))
    role_id = fields.Int(required=True, validate=validate.Range(min=1))

    @post_load
    def make_user_project_role(self, data: Dict[str, Any], **kwargs) -> UserProjectRole:
        return UserProjectRole(**data)

class BudgetSerializer(Schema):
    amount = fields.Float(required=True, validate=validate.Range(min=0))
    currency = fields.Str(required=True, validate=validate.Length(equal=3))

    @post_load
    def make_budget(self, data: Dict[str, Any], **kwargs) -> Budget:
        return Budget(**data)

class ProjectSerializer(Schema):
    id = fields.Int(required=True)
    name = fields.Str(required=True)
    description = fields.Str()
    budget = fields.Nested(BudgetSerializer)

    @post_load
    def make_project(self, data: Dict[str, Any], **kwargs) -> Project:
        return Project(**data)

class ClientSerializer(Schema):
    id = fields.Int(required=True)
    name = fields.Str(required=True)
    contact_info = fields.Str()

    @post_load
    def make_client(self, data: Dict[str, Any], **kwargs) -> Client:
        return Client(**data)