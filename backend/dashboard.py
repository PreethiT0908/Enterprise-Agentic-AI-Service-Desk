
import streamlit as st
import requests
import pandas as pd

# ==================================
# CONFIGURATION
# ==================================

API_BASE_URL = "http://127.0.0.1:8000/api/v1"
REQUEST_TIMEOUT = 30

st.set_page_config(
    page_title="Enterprise AI Service Desk",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Enterprise AI Service Desk")
st.caption("Agentic AI-powered IT Incident and Ticket Management System")

# ==================================
# HELPER FUNCTIONS
# ==================================

def get_api_error(response):
    try:
        return response.json()
    except ValueError:
        return response.text


def get_tickets():
    try:
        response = requests.get(
            f"{API_BASE_URL}/tickets/",
            timeout=REQUEST_TIMEOUT
        )

        if response.status_code == 200:
            data = response.json()

            if isinstance(data, list):
                return data

            st.error("Unexpected API response: expected a list of tickets.")
            st.json(data)
            return []

        st.error(f"Ticket API Error: {response.status_code}")
        st.write(get_api_error(response))
        return []

    except requests.RequestException as e:
        st.error(f"Backend Connection Error: {e}")
        return []


# ==================================
# CREATE NEW INCIDENT
# ==================================

st.header("📝 Create New Incident")

issue = st.text_area(
    "Describe your IT problem",
    placeholder="Example: My VPN is not connecting after password reset.",
    height=120
)

if st.button("🚀 Submit Incident", type="primary"):

    if not issue.strip():

        st.warning("Please enter an issue description.")

    else:

        try:
            with st.spinner("AI agents are processing your incident..."):

                response = requests.post(
                    f"{API_BASE_URL}/incidents",
                    json={"description": issue.strip()},
                    timeout=REQUEST_TIMEOUT
                )

            if response.status_code == 200:

                result = response.json()

                st.success("Incident processed successfully!")

                st.subheader("📋 Complete API Response")
                st.json(result)

                # Extract workflow result
                data = result.get("result", {})

                if not isinstance(data, dict):
                    data = {}

                # ==================================
                # INCIDENT DETAILS
                # ==================================

                if "incident" in data:
                    st.subheader("1. Incident Analysis")
                    st.json(data["incident"])

                # ==================================
                # VALIDATION
                # ==================================

                if "validation" in data:
                    st.subheader("2. Incident Validation")
                    st.json(data["validation"])

                # ==================================
                # KNOWLEDGE
                # ==================================

                if "knowledge" in data:
                    st.subheader("3. Knowledge Solutions")
                    st.json(data["knowledge"])

                # ==================================
                # TROUBLESHOOTING
                # ==================================

                if "troubleshooting" in data:
                    st.subheader("4. Troubleshooting")
                    st.json(data["troubleshooting"])

                # ==================================
                # AUTOMATION
                # ==================================

                if "automation" in data:
                    st.subheader("5. Automation")
                    st.json(data["automation"])

                # ==================================
                # DECISION
                # ==================================

                if "decision" in data:
                    st.subheader("6. Decision")
                    st.json(data["decision"])

                # ==================================
                # TICKET
                # ==================================

                if "ticket" in data:
                    st.subheader("7. Created Ticket")
                    st.json(data["ticket"])

                # ==================================
                # ROUTING
                # ==================================

                if "routing" in data:
                    st.subheader("8. Ticket Routing")
                    st.json(data["routing"])

                # ==================================
                # NOTIFICATION
                # ==================================

                if "notification" in data:
                    st.subheader("9. Notification")
                    st.json(data["notification"])

                if not data:
                    st.info(
                        "The API returned a response, "
                        "but no workflow result was found under 'result'."
                    )

            else:

                st.error(
                    f"Incident API Error: {response.status_code}"
                )
                st.json(get_api_error(response))

        except requests.Timeout:
            st.error("The backend request timed out. Please try again.")

        except requests.RequestException as e:
            st.error(f"Connection Error: {e}")

        except ValueError:
            st.error("The backend returned an invalid JSON response.")


# ==================================
# TICKET DASHBOARD
# ==================================

st.divider()
st.header("🎫 Ticket Dashboard")

tickets = get_tickets()

if tickets:

    df = pd.DataFrame(tickets)

    # Ensure expected columns exist
    for column in ["ticket_id", "status", "category"]:
        if column not in df.columns:
            df[column] = "Unknown"

    # ==================================
    # KPI METRICS
    # ==================================

    total_tickets = len(df)

    open_tickets = len(
        df[df["status"] == "OPEN"]
    )

    in_progress = len(
        df[df["status"] == "IN_PROGRESS"]
    )

    resolved = len(
        df[df["status"] == "RESOLVED"]
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Tickets", total_tickets)
    col2.metric("Open Tickets", open_tickets)
    col3.metric("In Progress", in_progress)
    col4.metric("Resolved", resolved)

    st.divider()

    # ==================================
    # SEARCH AND FILTERS
    # ==================================

    st.subheader("🔍 Search & Filters")

    col1, col2 = st.columns(2)

    search_ticket = col1.text_input(
        "Search Ticket ID"
    )

    status_filter = col2.selectbox(
        "Filter by Status",
        [
            "All",
            "OPEN",
            "IN_PROGRESS",
            "RESOLVED",
            "CLOSED"
        ]
    )

    filtered_df = df.copy()

    if search_ticket:
        filtered_df = filtered_df[
            filtered_df["ticket_id"]
            .astype(str)
            .str.contains(
                search_ticket,
                case=False,
                na=False
            )
        ]

    if status_filter != "All":
        filtered_df = filtered_df[
            filtered_df["status"] == status_filter
        ]

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    # ==================================
    # ANALYTICS
    # ==================================

    st.divider()
    st.header("📊 Ticket Analytics")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Tickets by Category")

        category_counts = df["category"].value_counts()

        if not category_counts.empty:
            st.bar_chart(category_counts)
        else:
            st.info("No category data available.")

    with col2:
        st.subheader("Tickets by Status")

        status_counts = df["status"].value_counts()

        if not status_counts.empty:
            st.bar_chart(status_counts)
        else:
            st.info("No status data available.")

    # ==================================
    # UPDATE TICKET STATUS
    # ==================================

    st.divider()
    st.header("⚙️ Ticket Status Management")

    ticket_options = (
        df["ticket_id"]
        .dropna()
        .astype(str)
        .tolist()
    )

    if ticket_options:

        selected_ticket = st.selectbox(
            "Select Ticket",
            ticket_options
        )

        new_status = st.selectbox(
            "Select New Status",
            [
                "OPEN",
                "IN_PROGRESS",
                "RESOLVED",
                "CLOSED"
            ]
        )

        if st.button("Update Ticket Status"):

            try:
                update_response = requests.put(
                    f"{API_BASE_URL}/tickets/{selected_ticket}/status",
                    params={"status": new_status},
                    timeout=REQUEST_TIMEOUT
                )

                if update_response.status_code in (200, 204):

                    st.success("Ticket status updated successfully!")

                    if update_response.content:
                        try:
                            st.json(update_response.json())
                        except ValueError:
                            st.write(update_response.text)

                    st.rerun()

                else:
                    st.error(
                        f"Status Update Failed: "
                        f"{update_response.status_code}"
                    )
                    st.write(get_api_error(update_response))

            except requests.RequestException as e:
                st.error(f"Unable to update ticket: {e}")

    else:
        st.info("No ticket IDs available for status management.")

else:

    st.info("No tickets found. Create a new incident to get started.")

# ==================================
# FOOTER
# ==================================

st.divider()

st.caption(
    "Enterprise Agentic AI IT Service Desk | "
    "Incident Analysis • Automation • Ticket Management"
)
