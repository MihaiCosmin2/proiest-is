from sqlalchemy.orm import Session
from app.models.ticket import Ticket, TicketStatus, PaymentStatus
from app.schemas.ticket import TicketCreate
import uuid


def create_ticket(db: Session, firebase_uid: str, ticket_data: TicketCreate):
    """
    Create a new ticket linked to a Firebase user (mock purchase for now).
    """
    ticket = Ticket(
        firebase_uid=firebase_uid,
        event_name=ticket_data.event_name,
        ticket_type=ticket_data.ticket_type,
        date=ticket_data.date,
        price=ticket_data.price,
        ticket_code=str(uuid.uuid4())[:8].upper(),
        status=TicketStatus.pending,
        payment_status=PaymentStatus.unpaid,
    )
    db.add(ticket)
    db.commit()
    db.refresh(ticket)
    return ticket


def confirm_ticket_payment(db: Session, ticket_code: str):
    """
    Mark a ticket as paid and activate it.
    """
    ticket = db.query(Ticket).filter_by(ticket_code=ticket_code).first()
    if not ticket:
        return None
    ticket.payment_status = PaymentStatus.paid
    ticket.status = TicketStatus.active
    db.commit()
    db.refresh(ticket)
    return ticket


def get_user_tickets(db: Session, firebase_uid: str):
    """
    Retrieve all tickets belonging to a Firebase user.
    """
    return db.query(Ticket).filter(Ticket.firebase_uid == firebase_uid).all()


def get_ticket_by_code(db: Session, code: str):
    return db.query(Ticket).filter_by(ticket_code=code).first()


def get_ticket(db: Session, ticket_id: int):
    return db.query(Ticket).filter(Ticket.id == ticket_id).first()


def mark_ticket_used(db: Session, code: str):
    """
    Mark a ticket as used (e.g. after QR scan).
    """
    ticket = get_ticket_by_code(db, code)
    if ticket:
        ticket.status = TicketStatus.used
        db.commit()
        db.refresh(ticket)
    return ticket


# def update_ticket(db: Session, ticket_id: int, update_data: TicketUpdate):
#     """
#     Update mutable fields on a ticket (admin use).
#     """
#     ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()
#     if not ticket:
#         return None
#     for key, value in update_data.dict(exclude_unset=True).items():
#         setattr(ticket, key, value)
#     db.commit()
#     db.refresh(ticket)
#     return ticket


def delete_ticket(db: Session, ticket_id: int):
    """
    Delete a ticket (admin only).
    """
    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()
    if ticket:
        db.delete(ticket)
        db.commit()
        return True
    return False
