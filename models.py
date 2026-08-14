from decimal import Decimal
from typing import Optional
from uuid import uuid4
from pydantic import BaseModel

from sqlmodel import Field, Relationship, SQLModel


class Group(SQLModel, table=True):
    id: str = Field(primary_key=True, default_factory=lambda: uuid4().hex)
    name: str = Field(...)

    consultants: list["Consultant"] = Relationship(back_populates="group")


class Consultant(SQLModel, table=True):
    id: str = Field(primary_key=True, default_factory=lambda: uuid4().hex)
    first_name: str = Field(...)
    last_name: str = Field(...)
    rate: Decimal = Field(ge=0)
    group_id: Optional[str] = Field(default=None, foreign_key="group.id")

    group: Optional[Group] = Relationship(back_populates="consultants")


class ConsultantForGroupDTO(BaseModel):
    id: str = Field(...)
    first_name: str = Field(...)
    last_name: str = Field(...)
    rate: Decimal = Field(...)
    group_id: Optional[str] = None


class GroupForConsultantDTO(BaseModel):
    id: str = Field(...)
    name: str = Field(...)


class GroupDTO(BaseModel):
    id: str = Field(...)
    name: str = Field(...)
    consultants: list[ConsultantForGroupDTO] = Field(default_factory=list)


class ConsultantDTO(BaseModel):
    id: str = Field(...)
    first_name: str = Field(...)
    last_name: str = Field(...)
    rate: Decimal = Field(...)
    group_id: Optional[str] = None
    group: Optional[GroupForConsultantDTO] = None