from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from enum import Enum


class TicketStatus(str, Enum):
    active = "active"
    used = "used"
    cancelled = "cancelled"


class TicketBase(BaseModel):
    event_name: str
    date: datetime
    price: float


class TicketCreate(TicketBase):
    pass


class TicketUpdate(BaseModel):
    status: Optional[TicketStatus] = None


class TicketOut(TicketBase):
    id: int
    status: TicketStatus
    created_at: datetime

    class Config:
        from_attributes = True
