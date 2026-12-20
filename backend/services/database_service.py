
from database import SessionLocal
from models.ticket import Ticket


def save_ticket(ticket_data):

    db = SessionLocal()

    try:
        ticket = Ticket(

            ticket_id=ticket_data["ticket_id"],

            category=ticket_data["category"],

            priority=ticket_data["priority"],

            status=ticket_data["status"],

            assigned_team=ticket_data.get("assigned_team"),

            summary=ticket_data["summary"],

            employee_username=ticket_data.get("employee_username"),

            assigned_engineer=ticket_data.get("assigned_engineer")

        )

        db.add(ticket)

        db.commit()

        db.refresh(ticket)

        return {
            "message": "Ticket saved successfully",
            "ticket_id": ticket.ticket_id,
            "assigned_team": ticket.assigned_team,
            "employee_username": ticket.employee_username,
            "assigned_engineer": ticket.assigned_engineer
        }

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()
