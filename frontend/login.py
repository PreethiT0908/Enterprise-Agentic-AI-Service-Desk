import streamlit as st
import requests

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Enterprise Agentic AI",
    page_icon="🤖",
    layout="centered"
)

# BACKEND URL
API_URL = "https://enterprise-agentic-ai-service-desk-4.onrender.com/api/v1"

# SESSION INITIALIZATION
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if "username" not in st.session_state:
    st.session_state.username = None

if "role" not in st.session_state:
    st.session_state.role = None

if "access_token" not in st.session_state:
    st.session_state.access_token = None


# LOGIN FUNCTION
def login_user(username, password):

    try:
        response = requests.post(
            f"{API_URL}/login",
            json={
                "username": username.strip(),
                "password": password
            },
            timeout=15
        )

        if response.status_code == 200:

            data = response.json()

            st.session_state.authenticated = True
            st.session_state.username = data["username"]
            st.session_state.role = data["role"]
            st.session_state.access_token = data["access_token"]

            return True, "Login successful"

        elif response.status_code == 401:
            return False, "Invalid username or password"

        elif response.status_code == 403:
            return False, "Your account is inactive or access is denied"

        else:
            return False, f"Login failed. Status code: {response.status_code}"

    except requests.exceptions.ConnectionError:
        return False, "Cannot connect to backend. Please start FastAPI."

    except requests.exceptions.Timeout:
        return False, "Login request timed out. Please try again."

    except requests.exceptions.RequestException:
        return False, "Unable to connect to authentication service."


# MAIN PAGE

st.title("🤖 Enterprise Agentic AI")
st.subheader("IT Service Desk Portal")

st.write(
    "Intelligent AI-powered IT incident management system"
)

st.divider()


# ALREADY AUTHENTICATED
if st.session_state.authenticated:

    st.success(
        f"Welcome, {st.session_state.username}!"
    )

    st.write(f"Role: {st.session_state.role}")

    role = st.session_state.role

    if role == "Admin":
        st.switch_page("pages/tickets.py")

    elif role == "Employee":
        st.switch_page("pages/app.py")

    elif role == "Support Engineer":
        st.switch_page("pages/support.py")

    else:
        st.error("Unknown user role.")
        st.stop()


# LOGIN FORM
else:

    st.header("Login")

    with st.form("login_form"):

        username = st.text_input(
            "Username",
            placeholder="Enter your username"
        )

        password = st.text_input(
            "Password",
            type="password",
            placeholder="Enter your password"
        )

        submitted = st.form_submit_button(
            "🚀 Login",
            width="stretch"
        )

    if submitted:

        if not username.strip() or not password:
            st.warning("Please enter both username and password.")

        else:

            with st.spinner("Authenticating..."):

                success, message = login_user(
                    username,
                    password
                )

            if success:

                st.success(message)
                st.rerun()

            else:
                st.error(message)


st.divider()

st.caption(
    "Enterprise Agentic AI | Intelligent IT Incident Management"
)
