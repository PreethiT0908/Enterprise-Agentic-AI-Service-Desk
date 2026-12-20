
from db_config import get_db_connection

def save_ticket(ticket):
    db = get_db_connection()

    try:
        cursor = db.cursor()

        try:
            cursor.execute("""
                INSERT INTO tickets
                (
                    ticket_id,
                    status,
                    category,
                    priority,
                    summary,
                    assigned_team,
                    employee_username,
                    assigned_engineer
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                ticket["ticket_id"],
                ticket["status"],
                ticket["category"],
                ticket["priority"],
                ticket["summary"],
                ticket.get("assigned_team"),
                ticket.get("employee_username"),
                ticket.get("assigned_engineer")
            ))

            db.commit()

        finally:
            cursor.close()

    finally:
        db.close()

    return {
        "message": "Ticket saved successfully",
        "ticket_id": ticket["ticket_id"]
    }
