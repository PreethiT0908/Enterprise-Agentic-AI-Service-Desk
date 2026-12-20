
def validate_incident(incident):

    summary = str(incident.get("summary", "")).strip().lower()

    # Reject empty descriptions
    if not summary:
        return {
            "valid": False,
            "reason": "Incident description is empty"
        }

    # Statements that indicate there is no active problem
    normal_statements = [
        "no issue",
        "no problem",
        "everything is working",
        "working perfectly",
        "working fine",
        "everything is fine",
        "issue resolved",
        "problem solved"
    ]

    for phrase in normal_statements:
        if phrase in summary:
            return {
                "valid": False,
                "reason": "User indicates there is no active problem"
            }

    # Common technical components and services
    technical_terms = [
        "computer", "laptop", "desktop", "pc",
        "wifi", "wi-fi", "internet", "network",
        "vpn", "server", "printer", "keyboard",
        "mouse", "monitor", "software", "application",
        "app", "browser", "website", "email",
        "login", "password", "database", "system",
        "device", "cloud", "api", "hardware",
        "outlook", "teams", "portal"
    ]

    # Words and phrases that indicate an actual problem
    problem_indicators = [
        "not working", "does not work", "doesn't work",
        "cannot", "can't", "unable", "error",
        "failed", "failure", "down", "slow",
        "stuck", "crash", "crashing", "issue",
        "problem", "broken", "disconnect",
        "disconnected", "unavailable", "not responding",
        "not loading", "no internet", "no access",
        "unable to access", "locked", "freeze",
        "freezing", "no connection"
    ]

    has_technical_term = any(
        term in summary for term in technical_terms
    )

    has_problem_indicator = any(
        phrase in summary for phrase in problem_indicators
    )

    # Accept only descriptions containing both signals
    if has_technical_term and has_problem_indicator:
        return {
            "valid": True,
            "reason": "Technical issue detected"
        }

    return {
        "valid": False,
        "reason": "Please describe a technical problem with a device, application, or service"
    }
