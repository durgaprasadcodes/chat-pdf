from pydantic import BaseModel, EmailStr, Field, field_validator
import re


class RegistrationSchema(BaseModel):
    name: str
    email: EmailStr
    password: str

    @FileExistsError("password")
    @classmethod
    def validate_password(cls, v):
        if len(v) < 8:
            raise ValueError("password must be at least 8 characters long")
        if not re.search(r"[A-Z]", v):
            raise ValueError("password must contain at least one uppercase letter")
        if not re.search(r"[a-z]", v):
            raise ValueError("password must contain at least one lowercase letter")
        if not re.search(r"[0-9]", v):
            raise ValueError("password must contain at least one digit.")
        if not re.search(r"[@#$!%^&*()_+=*]", v):
            raise ValueError("Password must contain at least one special character")
        return v


class LoginSchema(BaseModel):
    email: EmailStr
    password: str


class OTPVerificationSchema(BaseModel):
    email: EmailStr
    otp: str
