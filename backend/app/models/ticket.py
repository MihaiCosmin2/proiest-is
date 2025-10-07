from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, DECIMAL, Enum, func
from sqlalchemy.orm import relationship
from app.database import Base
import enum


class TicketStatus(str, enum.Enum):
    active = "active"
    used = "used"
    cancelled = "cancelled"


class Ticket(Base):
    __tablename__ = "Tickets"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("Users.user_id"), nullable=False)
    event_name = Column(String(255), nullable=False)
    date = Column(DateTime, nullable=False)
    price = Column(DECIMAL(10, 2), nullable=False)
    status = Column(Enum(TicketStatus), default=TicketStatus.active)
    created_at = Column(DateTime, server_default=func.now())

    user = relationship("User", back_populates="tickets")
