import streamlit as st
import requests
import pandas as pd

# PAGE CONFIGURATION

st.set_page_config(
    page_title="Support Engineer Dashboard",
    page_icon="👩‍💻",
    layout="wide"
)

API_URL = "https://enterprise-agentic-ai-service-desk-4.onrender.com/api/v1/tickets"
HISTORY_API_URL = "https://enterprise-agentic-ai-service-desk-4.onrender.com/api/v1/ticket-history"


# LOGIN CHECK

if not st.session_state.get("authenticated", False):
    st.warning("Please login first.")
    st.switch_page("login.py")
    st.stop()

if st.session_state.get("role") != "Support Engineer":
    st.error("Access denied. Support Engineer login required.")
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


# DASHBOARD HEADER

st.title("👩‍💻 Support Engineer Dashboard")
st.write(f"Welcome, {username}!")
st.caption("View and manage your assigned IT support tickets.")
st.divider()


# FETCH ASSIGNED TICKETS

try:
    response = requests.get(
        API_URL,
        headers=headers,
        timeout=15
    )

    response.raise_for_status()

    my_tickets = response.json()

    # NORMALIZE STATUS VALUES FOR DISPLAY

    for ticket in my_tickets:
        ticket["status"] = str(
            ticket.get("status", "")
        ).strip().upper()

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

    closed_count = sum(
        1 for ticket in my_tickets
        if ticket.get("status") == "CLOSED"
    )

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric("Assigned Tickets", total)
    col2.metric("Open", open_count)
    col3.metric("In Progress", in_progress_count)
    col4.metric("Resolved", resolved_count)
    col5.metric("Closed", closed_count)

    st.divider()


    # SEARCH AND FILTER

    st.subheader("🔎 Search and Filter")

    col1, col2 = st.columns(2)

    with col1:
        search_ticket = st.text_input(
            "Search Ticket ID",
            placeholder="Enter ticket ID"
        )

    with col2:
        status_filter = st.selectbox(
            "Filter by Status",
            [
                "All",
                "OPEN",
                "IN_PROGRESS",
                "RESOLVED",
                "CLOSED"
            ]
        )

    filtered_tickets = my_tickets.copy()

    if search_ticket.strip():
        filtered_tickets = [
            ticket for ticket in filtered_tickets
            if search_ticket.strip().lower()
            in str(ticket.get("ticket_id", "")).lower()
        ]

    if status_filter != "All":
        filtered_tickets = [
            ticket for ticket in filtered_tickets
            if ticket.get("status") == status_filter
        ]


    # ASSIGNED TICKET TABLE

    st.subheader("📋 My Assigned Tickets")

    st.caption(
        f"Showing {len(filtered_tickets)} of {total} assigned tickets"
    )

    if filtered_tickets:

        df = pd.DataFrame(filtered_tickets)

        st.dataframe(
            df,
            width="stretch",
            hide_index=True
        )

        st.divider()


        # TICKET DETAILS

        st.subheader("🔍 Ticket Details")

        ticket_ids = [
            ticket["ticket_id"]
            for ticket in filtered_tickets
        ]

        selected_ticket = st.selectbox(
            "Select Ticket",
            ticket_ids
        )

        current_ticket = next(
            ticket for ticket in filtered_tickets
            if ticket["ticket_id"] == selected_ticket
        )

        st.write("**Ticket ID:**", current_ticket.get("ticket_id"))
        st.write("**Description:**", current_ticket.get("summary"))
        st.write("**Category:**", current_ticket.get("category"))
        st.write("**Priority:**", current_ticket.get("priority"))
        st.write("**Assigned Team:**", current_ticket.get("assigned_team"))
        st.write("**Current Status:**", current_ticket.get("status"))

        st.divider()


        # UPDATE TICKET STATUS

        st.subheader("🔄 Update Ticket Status")

        current_status = current_ticket.get("status", "OPEN")

        allowed_statuses = [
            "OPEN",
            "IN_PROGRESS",
            "RESOLVED",
            "CLOSED"
        ]

        new_status = st.selectbox(
            "Select New Status",
            allowed_statuses,
            index=allowed_statuses.index(
                current_status
            ) if current_status in allowed_statuses else 0
        )

        if st.button(
            "Update Status",
            width="stretch"
        ):

            if new_status == current_status:
                st.info("The ticket already has this status.")

            else:
                try:
                    update_response = requests.put(
                        f"{API_URL}/{selected_ticket}/status",
                        json={"status": new_status},
                        headers=headers,
                        timeout=15
                    )

                    update_response.raise_for_status()

                    st.success(
                        f"{selected_ticket} updated to {new_status}!"
                    )

                    st.rerun()

                except requests.exceptions.HTTPError as error:
                    st.error("Status update failed.")
                    st.code(str(error))

                except requests.exceptions.RequestException as error:
                    st.error("Cannot connect to backend.")
                    st.code(str(error))

        st.divider()


        # SELECTED TICKET HISTORY

        st.subheader("📜 Ticket Status History")

        try:
            history_response = requests.get(
                HISTORY_API_URL,
                headers=headers,
                timeout=15
            )

            history_response.raise_for_status()

            history = history_response.json()

            ticket_history = [
                item for item in history
                if item.get("ticket_id") == selected_ticket
            ]

            if ticket_history:
                history_df = pd.DataFrame(ticket_history)

                st.dataframe(
                    history_df,
                    width="stretch",
                    hide_index=True
                )
            else:
                st.info("No status history available for this ticket.")

        except requests.exceptions.HTTPError as error:
            st.error("Unable to load ticket history.")
            st.code(str(error))

        except requests.exceptions.RequestException as error:
            st.error("Cannot connect to ticket history API.")
            st.code(str(error))

    else:
        st.info("No tickets match your search or filter.")


except requests.exceptions.HTTPError as error:

    if error.response is not None and error.response.status_code == 401:
        st.error("Session expired. Please login again.")
    else:
        st.error("Unable to retrieve assigned tickets.")
        st.code(str(error))

except requests.exceptions.RequestException as error:
    st.error("Cannot connect to backend.")
    st.code(str(error))


# LOGOUT

st.divider()

if st.button("Logout"):

    st.session_state.authenticated = False
    st.session_state.username = ""
    st.session_state.role = ""
    st.session_state.access_token = ""

    st.switch_page("login.py")
