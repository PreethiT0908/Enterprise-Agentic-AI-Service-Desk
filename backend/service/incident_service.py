
from workflow import run_workflow


def process_incident(description, employee_username):

    if not description or not description.strip():
        raise ValueError("Incident description is required")

    if not employee_username or not employee_username.strip():
        raise ValueError("Employee username is required")

    result = run_workflow(
        description.strip(),
        employee_username=employee_username.strip()
    )

    return {
        "status": "success",
        "result": result
    }
