from typing import Optional, List

from pydantic import BaseModel, Field
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String
from app.db.models import Role
from app.pydantic_models.cabinets import CabinetModel
from app.pydantic_models.subjects import SubjectModelResponse


class UserModel(BaseModel):
    name: Mapped[str] = mapped_column(String(100))
    password: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    role: Role = Field(Role.student)


class UserModelResponse(BaseModel):
    id: Mapped[str] = mapped_column(String(100), primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    role: Mapped[str] = mapped_column(String(100))
    cabinet: Optional[CabinetModel] = None
    subjects: List[SubjectModelResponse] = []

class TokenModel(BaseModel):
    access_token: str
    type_token: str = "Bearer"
