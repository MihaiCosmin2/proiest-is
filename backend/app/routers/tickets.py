from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.crud import ticket as crud_ticket
from app.schemas.ticket import TicketCreate, TicketOut, TicketUpdate
from app.auth.firebase_verify import get_current_firebase_user
from app.models.user import User

router = APIRouter(prefix="/api/tickets", tags=["Tickets"])


@router.post("/", response_model=TicketOut)
def create_ticket(
    ticket_data: TicketCreate,
    current_user=Depends(get_current_firebase_user),
    db: Session = Depends(get_db),
):
    ticket = crud_ticket.create_ticket(db, user_id=current_user.id, ticket_data=ticket_data)
    return ticket


@router.get("/me", response_model=list[TicketOut])
def get_my_tickets(
    user_data: dict = Depends(get_current_firebase_user),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter_by(email=user_data["email"]).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found in database")

    return crud_ticket.get_user_tickets(db, user_id=user.user_id)

@router.patch("/{ticket_id}", response_model=TicketOut)
def update_ticket(
    ticket_id: int,
    update_data: TicketUpdate,
    current_user=Depends(get_current_firebase_user),
    db: Session = Depends(get_db),
):
    ticket = crud_ticket.get_ticket(db, ticket_id)
    if not ticket or ticket.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return crud_ticket.update_ticket(db, ticket_id, update_data)


@router.delete("/{ticket_id}")
def delete_ticket(
    ticket_id: int,
    current_user=Depends(get_current_firebase_user),
    db: Session = Depends(get_db),
):
    ticket = crud_ticket.get_ticket(db, ticket_id)
    if not ticket or ticket.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Ticket not found")
    crud_ticket.delete_ticket(db, ticket_id)
    return {"detail": "Ticket deleted"}
