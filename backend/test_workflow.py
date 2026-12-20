from workflow import run_workflow


def test_service_desk_workflow():

    # Test Incident
    incident_text = (
        "The office printer is offline and not printing documents."
    )


    print("\n==============================")
    print("ENTERPRISE AI SERVICE DESK TEST")
    print("==============================")


    print("\nUSER ISSUE:")
    print(incident_text)



    # Run Agent Workflow

    result = run_workflow(
        incident_text
    )



    # Final Output

    print("\n==============================")
    print("FINAL WORKFLOW RESULT")
    print("==============================")


    print(result)



    # Ticket Details

    if "ticket" in result:


        print("\n==============================")
        print("TICKET DETAILS")
        print("==============================")


        ticket = result["ticket"]


        print(
            "Ticket ID:",
            ticket["ticket_id"]
        )


        print(
            "Status:",
            ticket["status"]
        )


        print(
            "Category:",
            ticket["category"]
        )


        print(
            "Priority:",
            ticket["priority"]
        )


        print(
            "Assigned Team:",
            ticket["assigned_team"]
        )



    # Notification

    if "notification" in result:


        print("\n==============================")
        print("NOTIFICATION")
        print("==============================")


        print(
            result["notification"]
        )



if __name__ == "__main__":

    test_service_desk_workflow()