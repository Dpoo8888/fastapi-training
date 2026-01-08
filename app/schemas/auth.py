from pydantic import BaseModel, EmailStr, ValidationInfo, field_validator

class LoginRequest(BaseModel):
    email: str
    password: str
class RegisterRequest(BaseModel):
    username: str
    email: EmailStr
    password: str
    confirm_password: str

    @field_validator("confirm_password")
    @classmethod
    def passwords_match(cls, v, info: ValidationInfo):
        password = info.data.get("password")
        if password and v != password:
            raise ValueError("Passwords do not match")
        return v
class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"