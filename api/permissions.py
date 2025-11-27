from flask import request
from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from typing import Any, Dict
from your_app.models import User

class IsAuthenticatedAndAuthorized:
    def __init__(self, required_permission: str):
        self.required_permission = required_permission

    def __call__(self, f: Any) -> Any:
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            current_user = get_jwt_identity()
            user = User.query.filter_by(id=current_user).first()
            if user and self.required_permission in user.permissions:
                return f(*args, **kwargs)
            return {"message": "Access forbidden: insufficient permissions"}, 403
        return wrapper

class UserSelectionView(Resource):
    @jwt_required()
    @IsAuthenticatedAndAuthorized(required_permission='view_users')
    def get(self) -> Dict[str, Any]:
        current_user = get_jwt_identity()
        users = User.query.all()
        return {"users": [user.to_dict() for user in users]}, 200

    @jwt_required()
    @IsAuthenticatedAndAuthorized(required_permission='manage_api_keys')
    def post(self) -> Dict[str, Any]:
        data = request.get_json()
        # Logic to create a new API key
        return {"message": "API key created successfully"}, 201