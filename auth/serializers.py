from pydantic import BaseModel, EmailStr, validator
from fastapi import HTTPException

class ActivationSerializer(BaseModel):
    password: str
    password_conf: str

    @validator('password')
    def validate_password(cls, password):
        if len(password) < 8:
            raise HTTPException(status_code=400, detail="Password must be at least 8 characters long.")
        if not any(char.isupper() for char in password):
            raise HTTPException(status_code=400, detail="Password must contain at least one uppercase letter.")
        if not any(char.islower() for char in password):
            raise HTTPException(status_code=400, detail="Password must contain at least one lowercase letter.")
        if not any(char.isdigit() for char in password):
            raise HTTPException(status_code=400, detail="Password must contain at least one digit.")
        if not any(char in "!@#$%^&*()-_=+[]{}|;:'\",.<>?/" for char in password):
            raise HTTPException(status_code=400, detail="Password must contain at least one special character.")
        return password

    @validator('password_conf')
    def validate_password_match(cls, password_conf, values):
        if 'password' in values and values['password'] != password_conf:
            raise HTTPException(status_code=400, detail="Passwords do not match.")
        return password_conf

class ForgotPasswordSerializer(BaseModel):
    email: EmailStr

    @validator('email')
    def validate_email(cls, email):
        if not email:
            raise HTTPException(status_code=400, detail="This field is required.")
        # Here you would typically check if the email exists in the database
        # if not email_exists_in_database(email):
        #     raise HTTPException(status_code=400, detail="Email does not exist in our records.")
        return email