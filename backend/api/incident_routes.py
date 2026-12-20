
from fastapi import APIRouter, HTTPException, Depends
from service.incident_service import process_incident
from core.security import get_current_user, require_role

router = APIRouter(
    prefix="/incidents",
    tags=["Incidents"]
)


@router.post("/")
def create_incident(
    data: dict,
    current_user: dict = Depends(require_role("Employee"))
):

    issue = data.get("description") or data.get("message")

    if not issue or not issue.strip():
        raise HTTPException(
            status_code=400,
            detail="Incident description is required"
        )

    # Get employee username from verified JWT token
    employee_username = current_user["username"]

    try:
        result = process_incident(
            issue.strip(),
            employee_username
        )

        return result

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to process incident"
        )
