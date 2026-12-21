
# -*- coding: utf-8 -*-

import streamlit as st
import requests

st.set_page_config(
    page_title="Employee Dashboard",
    page_icon="💻",
    layout="wide"
)

API_URL = "https://enterprise-agentic-ai-service-desk-4.onrender.com/api/v1/incidents/"
TICKETS_API_URL = "https://enterprise-agentic-ai-service-desk-4.onrender.com/api/v1/tickets"


# LOGIN CHECK

if not st.session_state.get("authenticated", False):
    st.warning("Please login first.")
    st.switch_page("login.py")
    st.stop()

if st.session_state.get("role") != "Employee":
    st.error("Access denied. Employee login required.")
    st.stop()

username = st.session_state.get("username", "")
access_token = st.session_state.get("access_token", "")

if not username or not access_token:
    st.error("Login information missing. Please login again.")
    st.session_state.authenticated = False
    st.switch_page("login.py")
    st.stop()


# JWT AUTHENTICATION HEADER

headers = {
    "Authorization": f"Bearer {access_token}"
}


# STORE LATEST AI RESULT

if "latest_ai_result" not in st.session_state:
    st.session_state.latest_ai_result = None


# EMPLOYEE DASHBOARD

st.title("💻 Employee IT Service Desk")
st.write(f"Welcome, {username}!")
st.caption(
    "Report technical problems and track your support requests."
)

st.divider()


# FETCH EMPLOYEE TICKETS

my_tickets = []

try:
    response = requests.get(
        TICKETS_API_URL,
        headers=headers,
        timeout=15
    )

    response.raise_for_status()

    # Backend already filters tickets by authenticated employee
    my_tickets = response.json()

except requests.exceptions.HTTPError as error:

    if error.response.status_code == 401:
        st.error("Session expired. Please login again.")
    else:
        st.error("Unable to load your tickets.")
        st.code(str(error))

except requests.exceptions.RequestException as error:

    st.error("Cannot connect to backend.")
    st.code(str(error))


# DASHBOARD METRICS

total = len(my_tickets)

open_count = sum(
    1 for ticket in my_tickets
    if ticket.get("status") == "OPEN"
)

in_progress_count = sum(
    1 for ticket in my_tickets
    if ticket.get("status") == "IN_PROGRESS"
)

resolved_count = sum(
    1 for ticket in my_tickets
    if ticket.get("status") == "RESOLVED"
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("My Incidents", total)
col2.metric("Open", open_count)
col3.metric("In Progress", in_progress_count)
col4.metric("Resolved", resolved_count)

st.divider()


# SUBMIT NEW INCIDENT

st.subheader("📝 Submit a New Incident")

with st.form("incident_form"):

    description = st.text_area(
        "Describe your IT problem",
        placeholder=(
            "Example: My VPN is not connecting "
            "after password reset."
        )
    )

    submitted = st.form_submit_button(
        "Submit Incident",
        width="stretch"
    )


if submitted:

    if not description.strip():

        st.warning("Please enter your incident description.")

    else:

        try:
            with st.spinner(
                "AI agents are analysing your incident..."
            ):

                response = requests.post(
                    API_URL,
                    json={
                        "description": description.strip()
                    },
                    headers=headers,
                    timeout=120
                )

            response.raise_for_status()

            api_data = response.json()
            result = api_data.get("result", {})

            st.session_state.latest_ai_result = result

            st.success(
                "Your incident has been submitted successfully!"
            )

            st.rerun()

        except requests.exceptions.HTTPError as error:

            st.error("Incident submission failed.")
            st.code(str(error))

        except requests.exceptions.RequestException as error:

            st.error("Cannot connect to incident service.")
            st.code(str(error))


# LATEST AI WORKFLOW OUTPUT

if st.session_state.latest_ai_result:

    st.subheader("🤖 Latest AI Workflow Output")
    st.json(st.session_state.latest_ai_result)

    st.divider()


# EMPLOYEE TICKET HISTORY

st.subheader("📋 My Incident History")

if my_tickets:

    for ticket in my_tickets:

        ticket_id = ticket.get("ticket_id", "Unknown")
        status = ticket.get("status", "OPEN")

        with st.expander(
            f"{ticket_id} - {status}"
        ):

            st.write("Ticket ID:", ticket_id)

            st.write(
                "Description:",
                ticket.get("summary", "Not available")
            )

            st.write(
                "Category:",
                ticket.get("category", "Not available")
            )

            st.write(
                "Priority:",
                ticket.get("priority", "Not available")
            )

            st.write(
                "Assigned Team:",
                ticket.get("assigned_team") or "Not assigned"
            )

            st.write(
                "Support Engineer:",
                ticket.get("assigned_engineer") or "Not assigned"
            )

            if status == "RESOLVED":

                st.success("Status: RESOLVED")

            elif status == "OPEN":

                st.warning("Status: OPEN")

            elif status == "IN_PROGRESS":

                st.info("Status: IN PROGRESS")

            else:

                st.write("Status:", status)

else:

    st.info("No incidents submitted yet.")


st.divider()


# LOGOUT

if st.button("Logout"):

    st.session_state.authenticated = False
    st.session_state.username = ""
    st.session_state.role = ""
    st.session_state.access_token = ""
    st.session_state.latest_ai_result = None

    st.switch_page("login.py")
