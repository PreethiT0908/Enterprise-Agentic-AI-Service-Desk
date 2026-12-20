
from agents.incident_agent import analyze_incident
from agents.validation_agent import validate_incident
from agents.knowledge_agent import search_knowledge
from agents.troubleshooting_agent import get_troubleshooting_steps
from agents.automation_agent import automate_resolution
from agents.decision_agent import make_decision
from agents.ticket_agent import create_ticket
from agents.routing_agent import route_ticket
from agents.notification_agent import send_notification

from services.ticket_service import save_ticket


def run_workflow(incident_text, employee_username=None):

    # 1. Incident Analysis
    incident = analyze_incident(incident_text)
    print("\nINCIDENT ANALYSIS:", incident)

    if not isinstance(incident, dict) or "error" in incident:
        return {
            "incident": incident,
            "validation": {
                "valid": False,
                "reason": "Incident analysis failed"
            },
            "incident_status": "INVALID",
            "message": "Incident analysis failed."
        }

    # 2. Validation
    validation = validate_incident(incident)
    print("\nVALIDATION:", validation)

    if not validation["valid"]:
        return {
            "incident": incident,
            "validation": validation,
            "incident_status": "INVALID",
            "message": "No valid incident detected. Ticket not created."
        }

    # 3. Knowledge Agent
    knowledge = search_knowledge(incident["category"])
    print("\nKNOWLEDGE:", knowledge)

    # 4. Troubleshooting Agent
    troubleshooting = get_troubleshooting_steps(
        incident["category"]
    )
    print("\nTROUBLESHOOTING:", troubleshooting)

    # 5. Automation Agent
    automation = automate_resolution(
        incident["category"]
    )
    print("\nAUTOMATION:", automation)

    # 6. Decision Agent
    decision = make_decision(automation)
    print("\nDECISION:", decision)

    result = {
        "incident": incident,
        "validation": validation,
        "knowledge": knowledge,
        "troubleshooting": troubleshooting,
        "automation": automation,
        "decision": decision
    }

    # 7. If resolved, close incident
    if decision["resolved"]:
        result["incident_status"] = "RESOLVED"
        result["ticket"] = None
        result["message"] = (
            "Issue resolved successfully. No ticket created."
        )
        print("\nINCIDENT RESOLVED - NO TICKET CREATED")
        return result

    # 8. Route to support team
    routing = route_ticket(incident["category"])
    print("\nROUTING:", routing)

    # 9. Create ticket
    ticket = create_ticket(
        incident["category"],
        incident["urgency"],
        incident["summary"]
    )

    ticket["assigned_team"] = routing["assigned_team"]
    ticket["employee_username"] = employee_username
    ticket["assigned_engineer"] = None

    print("\nFINAL TICKET:", ticket)

    # 10. Save ticket
    save_ticket(ticket)

    # 11. Send notification
    notification = send_notification(
        ticket["ticket_id"],
        ticket["assigned_team"]
    )

    print("\nNOTIFICATION:", notification)

    result.update({
        "ticket": ticket,
        "routing": routing,
        "notification": notification,
        "incident_status": "OPEN",
        "message": "Ticket created successfully."
    })

    return result
