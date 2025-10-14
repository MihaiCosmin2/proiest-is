import uuid
from sqlalchemy import DECIMAL, Column, Integer, String, ForeignKey, Enum, DateTime, func
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from app.database import Base

class TicketStatus(str, enum.Enum):
    pending = "pending"  #waiting payment confirmation
    active = "active"   #usable
    used = "used"   #scanned
    cancelled = "cancelled"     #cancelled by site owner

class PaymentStatus(str, enum.Enum):
    unpaid = "unpaid"
    paid = "paid"
    #FAILED = "failed"


class Ticket(Base):
    __tablename__ = "Tickets"

    id = Column(Integer, primary_key=True, index=True)
    firebase_uid = Column(String(128), ForeignKey("Users.firebase_uid"), nullable=True)
    event_name = Column(String(255), nullable=False)
    ticket_type = Column(String(100), default="standard")
    date = Column(DateTime, nullable=False)
    price = Column(DECIMAL(10, 2), nullable=False)
    ticket_code = Column(String(64), unique=True, nullable=True)
    purchase_date = Column(DateTime, server_default=func.now())
    status = Column(Enum(TicketStatus, name="ticketstatus_lower"), default=TicketStatus.pending)
    payment_status = Column(Enum(PaymentStatus, name="paymentstatus_lower"), default=PaymentStatus.unpaid)

    created_at = Column(DateTime, server_default=func.now())

    user = relationship("User", back_populates="tickets")
