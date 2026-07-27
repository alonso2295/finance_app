from __future__ import annotations

import uuid
from datetime import datetime

from pydantic import BaseModel, Field

from app.domain.entities.enums import CategoryType


class CategoryCreateRequest(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    type: CategoryType
    color: str | None = Field(default=None, max_length=20)
    icon: str | None = Field(default=None, max_length=50)


class CategoryUpdateRequest(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    color: str | None = Field(default=None, max_length=20)
    icon: str | None = Field(default=None, max_length=50)


class CategoryResponse(BaseModel):
    id: uuid.UUID
    name: str
    type: CategoryType
    color: str | None
    icon: str | None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
