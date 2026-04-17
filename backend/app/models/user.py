from pydantic import BaseModel


class UserModel(BaseModel):
    name: str
    email: str
    role: str
    password_hash: str
