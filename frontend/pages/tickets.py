
# -*- coding: utf-8 -*-

import streamlit as st
import requests
import pandas as pd

st.set_page_config(
    page_title="Admin Dashboard",
    page_icon="🛠️",
    layout="wide"
)

API_URL = "https://enterprise-agentic-ai-service-desk-4.onrender.com/api/v1/tickets"
HISTORY_API_URL = "https://enterprise-agentic-ai-service-desk-4.onrender.com/api/v1/ticket-history"

# LOGIN CHECK

if not st.session_state.get("authenticated", False):
    st.warning("Please login first.")
    st.switch_page("login.py")
    st.stop()

if st.session_state.get("role") != "Admin":
    st.error("Access denied. Admin login required.")
    st.stop()

# JWT AUTHENTICATION HEADER

access_token = st.session_state.get("access_token")

if not access_token:
    st.error("Authentication token missing. Please login again.")
    st.session_state.authenticated = False
    st.switch_page("login.py")
    st.stop()

headers = {
    "Authorization": f"Bearer {access_token}"
}

# DASHBOARD HEADER

st.title("🛠️ Admin Dashboard")
st.write("Manage and monitor all employee IT incidents.")
st.divider()

# FETCH TICKETS

try:
    response = requests.get(
        API_URL,
        headers=headers,
        timeout=15
    )
    response.raise_for_status()

    tickets = response.json()

    if tickets:

        df = pd.DataFrame(tickets)

        # DASHBOARD METRICS

        total = len(df)

        open_count = (df["status"] == "OPEN").sum()

        in_progress_count = (
            df["status"] == "IN_PROGRESS"
        ).sum()

        resolved_count = (
            df["status"] == "RESOLVED"
        ).sum()

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Tickets", total)
        col2.metric("Open Tickets", int(open_count))
        col3.metric("In Progress", int(in_progress_count))
        col4.metric("Resolved", int(resolved_count))

        st.divider()

        # SEARCH AND FILTER

        st.subheader("🔎 Search and Filter Tickets")

        col1, col2, col3 = st.columns(3)

        with col1:
            search_ticket = st.text_input(
                "Search Ticket ID",
                placeholder="Enter ticket ID"
            )

        with col2:
            status_filter = st.selectbox(
                "Filter by Status",
                ["All", "OPEN", "IN_PROGRESS", "RESOLVED"]
            )

        with col3:
            priority_filter = st.selectbox(
                "Filter by Priority",
                ["All"] + sorted(
                    df["priority"].dropna().astype(str).unique().tolist()
                )
            )

        filtered_df = df.copy()

        if search_ticket.strip():
            filtered_df = filtered_df[
                filtered_df["ticket_id"].astype(str).str.contains(
                    search_ticket.strip(),
                    case=False,
                    na=False
                )
            ]

        if status_filter != "All":
            filtered_df = filtered_df[
                filtered_df["status"] == status_filter
            ]

        if priority_filter != "All":
            filtered_df = filtered_df[
                filtered_df["priority"].astype(str) == priority_filter
            ]

        # DISPLAY FILTERED TICKETS

        st.subheader("📋 All Employee Tickets")

        st.caption(
            f"Showing {len(filtered_df)} of {total} tickets"
        )

        if not filtered_df.empty:

            st.dataframe(
                filtered_df,
                width="stretch",
                hide_index=True
            )

        else:
            st.warning("No tickets match your search or filters.")

        st.divider()

        # ASSIGN SUPPORT ENGINEER

        st.subheader("👨‍💻 Assign Support Engineer")

        ticket_ids = (
            df["ticket_id"]
            .dropna()
            .astype(str)
            .tolist()
        )

        selected_ticket = st.selectbox(
            "Select Ticket ID",
            ticket_ids
        )

        engineer_name = st.selectbox(
            "Select Support Engineer",
            ["support"]
        )

        if st.button(
            "Assign Engineer",
            width="stretch"
        ):

            try:
                assign_response = requests.put(
                    f"{API_URL}/{selected_ticket}/assign",
                    json={
                        "assigned_engineer": engineer_name
                    },
                    headers=headers,
                    timeout=15
                )

                assign_response.raise_for_status()

                st.success(
                    f"{engineer_name} assigned to {selected_ticket} successfully!"
                )

                st.rerun()

            except requests.exceptions.RequestException as error:
                st.error("Assignment failed.")
                st.code(str(error))

    else:
        st.info("No tickets found.")

except requests.exceptions.HTTPError as error:

    if error.response.status_code == 401:
        st.error("Session expired. Please login again.")
    else:
        st.error("Unable to retrieve tickets.")
        st.code(str(error))

except requests.exceptions.RequestException as error:

    st.error("Cannot connect to backend.")
    st.code(str(error))


# TICKET STATUS HISTORY

st.divider()

st.subheader("📜 Ticket Status History")

try:

    history_response = requests.get(
        HISTORY_API_URL,
        headers=headers,
        timeout=15
    )

    history_response.raise_for_status()

    history = history_response.json()

    if history:

        history_df = pd.DataFrame(history)

        st.dataframe(
            history_df,
            width="stretch",
            hide_index=True
        )

    else:
        st.info("No ticket history available.")

except requests.exceptions.HTTPError as error:

    st.error("Unable to load ticket history.")
    st.code(str(error))

except requests.exceptions.RequestException as error:

    st.error("Unable to connect to ticket history API.")
    st.code(str(error))


# LOGOUT

st.divider()

if st.button("Logout"):

    st.session_state.authenticated = False
    st.session_state.username = ""
    st.session_state.role = ""
    st.session_state.access_token = ""

    st.switch_page("login.py")
