from typing import Any
import re

class InvalidInputError(Exception):
    pass

def validate_user_input(user_input: str) -> bool:
    if not isinstance(user_input, str):
        raise InvalidInputError("Input must be a string.")
    
    if len(user_input) < 1 or len(user_input) > 255:
        raise InvalidInputError("Input length must be between 1 and 255 characters.")
    
    sql_injection_patterns = [
        r"(\b(SELECT|INSERT|UPDATE|DELETE|DROP|CREATE|ALTER|TRUNCATE|EXEC|UNION|--|#|;)\b)",
        r"(\b(OR|AND)\b\s+\w+\s*=\s*[\d'\"%])",
        r"(\b(SELECT|FROM|WHERE|LIKE|IN|HAVING|JOIN)\b\s*[^;]*)"
    ]
    
    for pattern in sql_injection_patterns:
        if re.search(pattern, user_input, re.IGNORECASE):
            raise InvalidInputError("Input contains SQL injection patterns.")
    
    if not re.match(r'^[\w\s-]*$', user_input):
        raise InvalidInputError("Input must contain only valid characters (alphanumeric, spaces, and hyphens).")
    
    return True