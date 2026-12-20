
from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel

from db_config import get_db_connection
from core.security import get_current_user, require_role


# ROUTER DECLARATION
router = APIRouter(tags=["Tickets"])


# REQUEST MODELS

class EngineerAssignment(BaseModel):
    assigned_engineer: str


class TicketStatusUpdate(BaseModel):
    status: str


# 1. GET ALL TICKETS - ROLE BASED ACCESS

@router.get("/tickets")
def get_all_tickets(
    current_user: dict = Depends(get_current_user)
):

    conn = None
    cursor = None

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        role = current_user["role"]
        username = current_user["username"]

        if role == "Admin":
            cursor.execute("""
                SELECT *
                FROM tickets
                ORDER BY ticket_id DESC
            """)

        elif role == "Employee":
            cursor.execute("""
                SELECT *
                FROM tickets
                WHERE employee_username = %s
                ORDER BY ticket_id DESC
            """, (username,))

        elif role == "Support Engineer":
            cursor.execute("""
                SELECT *
                FROM tickets
                WHERE assigned_engineer = %s
                ORDER BY ticket_id DESC
            """, (username,))

        else:
            raise HTTPException(
                status_code=403,
                detail="Access denied"
            )

        columns = [desc[0] for desc in cursor.description]
        rows = cursor.fetchall()

        return [
            dict(zip(columns, row))
            for row in rows
        ]

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve tickets"
        )

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


# 2. ASSIGN TICKET - ADMIN ONLY

@router.put("/tickets/{ticket_id}/assign")
def assign_ticket(
    ticket_id: str,
    data: EngineerAssignment,
    current_user: dict = Depends(require_role("Admin"))
):

    conn = None
    cursor = None

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE tickets
            SET assigned_engineer = %s
            WHERE ticket_id = %s
            RETURNING ticket_id
        """, (data.assigned_engineer.strip(), ticket_id))

        result = cursor.fetchone()

        if result is None:
            raise HTTPException(
                status_code=404,
                detail="Ticket not found"
            )

        conn.commit()

        return {
            "status": "success",
            "message": "Ticket assigned successfully",
            "ticket_id": ticket_id
        }

    except HTTPException:
        if conn:
            conn.rollback()
        raise

    except Exception:
        if conn:
            conn.rollback()
        raise HTTPException(
            status_code=500,
            detail="Unable to assign ticket"
        )

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


# 3. UPDATE TICKET STATUS - ASSIGNED SUPPORT ENGINEER ONLY

@router.put("/tickets/{ticket_id}/status")
def update_ticket_status(
    ticket_id: str,
    data: TicketStatusUpdate,
    current_user: dict = Depends(
        require_role("Support Engineer")
    )
):

    conn = None
    cursor = None

    allowed_statuses = [
        "OPEN",
        "IN_PROGRESS",
        "RESOLVED",
        "CLOSED"
    ]

    new_status = data.status.strip().upper()

    if new_status not in allowed_statuses:
        raise HTTPException(
            status_code=400,
            detail="Invalid ticket status"
        )

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        username = current_user["username"]

        cursor.execute("""
            SELECT status
            FROM tickets
            WHERE ticket_id = %s
              AND assigned_engineer = %s
        """, (ticket_id, username))

        ticket = cursor.fetchone()

        if ticket is None:
            raise HTTPException(
                status_code=404,
                detail="Ticket not found or not assigned to you"
            )

        old_status = ticket[0]

        cursor.execute("""
            UPDATE tickets
            SET status = %s
            WHERE ticket_id = %s
              AND assigned_engineer = %s
        """, (new_status, ticket_id, username))

        cursor.execute("""
            INSERT INTO ticket_history (
                ticket_id,
                old_status,
                new_status,
                updated_at
            )
            VALUES (%s, %s, %s, NOW())
        """, (ticket_id, old_status, new_status))

        conn.commit()

        return {
            "status": "success",
            "message": "Ticket status updated",
            "ticket_id": ticket_id,
            "old_status": old_status,
            "new_status": new_status
        }

    except HTTPException:
        if conn:
            conn.rollback()
        raise

    except Exception:
        if conn:
            conn.rollback()
        raise HTTPException(
            status_code=500,
            detail="Unable to update ticket status"
        )

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


# 4. GET TICKET HISTORY - ADMIN AND ASSIGNED SUPPORT ENGINEER

@router.get("/ticket-history")
def get_ticket_history(
    current_user: dict = Depends(get_current_user)
):

    conn = None
    cursor = None

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        role = current_user["role"]
        username = current_user["username"]

        if role == "Admin":

            cursor.execute("""
                SELECT id, ticket_id, old_status,
                       new_status, updated_at
                FROM ticket_history
                ORDER BY id DESC
            """)

        elif role == "Support Engineer":

            cursor.execute("""
                SELECT h.id, h.ticket_id, h.old_status,
                       h.new_status, h.updated_at
                FROM ticket_history h
                INNER JOIN tickets t
                    ON h.ticket_id = t.ticket_id
                WHERE t.assigned_engineer = %s
                ORDER BY h.id DESC
            """, (username,))

        else:
            raise HTTPException(
                status_code=403,
                detail="You do not have permission to view ticket history"
            )

        rows = cursor.fetchall()

        return [
            {
                "id": row[0],
                "ticket_id": row[1],
                "old_status": row[2],
                "new_status": row[3],
                "updated_at": str(row[4])
            }
            for row in rows
        ]

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve ticket history"
        )

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()
