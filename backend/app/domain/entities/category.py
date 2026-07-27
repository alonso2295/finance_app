from __future__ import annotations

import uuid
from dataclasses import dataclass
from datetime import datetime

from app.domain.entities.enums import CategoryType


@dataclass
class Category:
    id: uuid.UUID
    user_id: uuid.UUID
    name: str
    type: CategoryType
    color: str | None
    icon: str | None
    created_at: datetime
    updated_at: datetime


DEFAULT_INCOME_CATEGORIES = ["Sueldo"]

DEFAULT_EXPENSE_CATEGORIES = [
    "Alimentación",
    "Transporte",
    "Vivienda",
    "Luz",
    "Agua",
    "Internet",
    "Teléfono",
    "Salud",
    "Educación",
    "Entretenimiento",
    "Otros",
]
