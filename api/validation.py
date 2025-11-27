from flask import Blueprint, request, jsonify
from typing import Dict, Any, List

validation_bp = Blueprint('validation', __name__)

class ValidationError(Exception):
    def __init__(self, errors: Dict[str, List[str]]):
        self.errors = errors

def validate_required_fields(data: Dict[str, Any], required_fields: List[str]) -> None:
    errors = {}
    for field in required_fields:
        if field not in data or not data[field]:
            errors[field] = [f"{field} is required."]
    if errors:
        raise ValidationError(errors)

@validation_bp.route('/validate', methods=['POST'])
def validate():
    data = request.json
    required_fields = ['name', 'email', 'password']
    
    try:
        validate_required_fields(data, required_fields)
        return jsonify({"message": "Validation successful."}), 200
    except ValidationError as e:
        return jsonify({"errors": e.errors}), 400