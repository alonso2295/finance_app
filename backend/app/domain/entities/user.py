from __future__ import annotations

import uuid
from dataclasses import dataclass
from datetime import datetime


@dataclass
class User:
    id: uuid.UUID
    username: str
    email: str
    password_hash: str
    created_at: datetime
    updated_at: datetime
