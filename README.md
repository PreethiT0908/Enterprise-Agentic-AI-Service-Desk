# Enterprise Agentic AI Service Desk

An AI-powered IT Service Desk that automates incident analysis, troubleshooting, ticket creation, and support-team routing using multiple intelligent agents.

## 1. Project Overview

The **Enterprise Agentic AI Service Desk** is an intelligent IT support platform designed to simplify and automate IT incident management.

The system uses multiple AI agents and rule-based components to analyze IT problems, retrieve knowledge-base solutions, perform troubleshooting, attempt automated remediation, and create support tickets when issues remain unresolved.

It provides separate dashboards for Admins, Employees, and Support Engineers.

## 2. Problem Statement

Traditional IT support systems depend heavily on manual incident handling. This can increase response times, operational costs, and the workload of IT support teams.

Common issues include:
- VPN connectivity problems
- WiFi and network failures
- Printer issues
- Password-related problems
- Email and server issues

This project aims to reduce repetitive support work through an agent-based incident management workflow.

## 3. Objectives

- Automate IT incident analysis.
- Identify incident categories and urgency.
- Retrieve relevant solutions from a knowledge base.
- Provide troubleshooting steps.
- Attempt automated remediation.
- Create tickets for unresolved incidents.
- Route tickets to appropriate support teams.
- Maintain ticket status history.
- Provide role-based dashboards.
- Store incident and ticket information in PostgreSQL.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI | REST API |
| Streamlit | Web dashboards |
| Flutter and Dart | Mobile application prototype |
| PostgreSQL | Database |
| SQLAlchemy | Database connectivity |
| Groq AI | AI-powered incident analysis |
| Uvicorn | API server |
| JWT | Authentication |
| Pandas | Dashboard data handling |
| Requests | HTTP communication |

## 5. System Architecture

```text
             Employee
                |
                v
       Streamlit Dashboard
                |
                v
          FastAPI Backend
                |
                v
          JWT Authentication
                |
                v
          Workflow Engine
                |
                v
          AI Agent System
                |
      +---------+----------+
      |         |          |
   Analysis  Knowledge  Troubleshooting
      |         |          |
      +---------+----------+
                |
                v
         Automation Agent
                |
                v
          Decision Agent
                |
         +------+------+
         |             |
      Resolved     Unresolved
         |             |
      Complete     Ticket Creation
                       |
                       v
                 Routing Agent
                       |
                       v
                Support Team
                       |
                       v
                  PostgreSQL
```

## 6. Project Structure

```text
Enterprise-Agentic-AI-Service-Desk/
|
|-- backend/
|   |-- agents/
|   |-- api/
|   |-- core/
|   |-- database/
|   |-- knowledge_base/
|   |-- models/
|   |-- schemas/
|   |-- services/
|   |-- service/
|   |-- tools/
|   |-- main.py
|   |-- auth.py
|   |-- workflow.py
|   |-- create_tables.py
|   |-- create_users.py
|   |-- requirements.txt
|
|-- frontend/
|   |-- pages/
|   |   |-- app.py
|   |   |-- support.py
|   |   |-- tickets.py
|   |-- login.py
|
|-- mobile_app/
|   |-- lib/
|       |-- main.dart
|
|-- docs/
|   |-- architecture.docx
|   |-- Project_Report.docx
|   |-- workflow.docx
|
|-- tests/
|   |-- run_app.py
|
|-- backup/
|-- .gitignore
|-- .python-version
|-- README.md
|-- requirements.txt
|-- run_app.py
```

## 7. AI Agents and Workflow

The system contains eight agents/components:

1. **Incident Agent:** Uses Groq AI to analyze incidents and extract category, device, urgency, and summary.
2. **Validation Agent:** Validates incident descriptions using predefined rules.
3. **Knowledge Agent:** Retrieves relevant solutions from the knowledge base.
4. **Troubleshooting Agent:** Provides predefined troubleshooting steps.
5. **Automation Agent:** Attempts available remediation actions.
6. **Decision Agent:** Determines whether the incident should be considered resolved or a ticket should be created.
7. **Ticket Agent:** Generates a ticket for unresolved incidents.
8. **Routing Agent:** Routes tickets to the appropriate support team.

The Notification Agent generates a ticket notification message after ticket creation.

## 8. Main Features

### Employee Dashboard
- Submit new IT incidents.
- View AI workflow results.
- Track personal incidents.
- View ticket priority and status.
- View assigned support team and engineer.

### Support Engineer Dashboard
- View assigned tickets.
- Search tickets by ID.
- Filter tickets by status.
- View ticket details.
- Update ticket status.
- View ticket status history.

### Admin Dashboard
- View all employee tickets.
- Monitor ticket statistics.
- Search and filter tickets.
- Assign tickets to Support Engineers.
- View ticket status history.

### Authentication and Security
- JWT-based authentication.
- Password hashing.
- Role-based access control.
- Protected API endpoints.

## 9. API Endpoints

Base URL:

```text
http://127.0.0.1:8000
```

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/v1/login` | User login |
| POST | `/api/v1/incidents/` | Submit an incident |
| GET | `/api/v1/tickets` | Retrieve permitted tickets |
| PUT | `/api/v1/tickets/{ticket_id}/assign` | Assign an engineer |
| PUT | `/api/v1/tickets/{ticket_id}/status` | Update ticket status |
| GET | `/api/v1/ticket-history` | Retrieve permitted ticket history |

API documentation is available through:

```text
http://127.0.0.1:8000/docs
```

## 10. Database Design

PostgreSQL stores the application's information.

Main database tables:

- **users:** Usernames, password hashes, roles, and account status.
- **tickets:** Ticket ID, category, priority, status, summary, assigned team, employee, and engineer.
- **ticket_history:** Ticket status changes and timestamps.

## 11. Installation and Setup

### Prerequisites

- Python 3.13
- PostgreSQL
- Git
- Flutter SDK (for mobile development)

### Step 1: Clone the repository

```bash
git clone https://github.com/PreethiT0908/Enterprise-Agentic-AI-Service-Desk.git
cd Enterprise-Agentic-AI-Service-Desk
```

### Step 2: Install frontend dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 3: Install backend dependencies

```bash
cd backend
python -m pip install -r requirements.txt
cd ..
```

### Step 4: Configure environment variables

Create a `.env` file inside the `backend` directory.

Configure these variables:

```env
GROQ_API_KEY=your_groq_api_key

DB_HOST=localhost
DB_NAME=service_desk
DB_USER=your_database_username
DB_PASSWORD=your_database_password
DB_PORT=5432

JWT_SECRET_KEY=your_secure_secret_key
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=60
```

Replace the example values with your own configuration. Never commit real credentials or API keys to GitHub.

### Step 5: Create database tables

From the project root:

```bash
cd backend
python create_tables.py
```

### Step 6: Create application users

```bash
python create_users.py
```

The script prompts for passwords securely.

## 12. Running the Application

Start the backend in one terminal:

```bash
cd backend
uvicorn main:app --reload
```

Start the frontend in another terminal:

```bash
cd frontend
streamlit run login.py
```

Open the Streamlit URL displayed in the terminal.

The FastAPI documentation is available at:

```text
http://127.0.0.1:8000/docs
```

## 13. Mobile Application

The project includes a Flutter mobile application prototype.

Current capabilities:
- Enter an IT issue.
- Validate empty descriptions.
- Submit an incident through HTTP.
- Display backend responses.
- Display connection errors.

Mobile authentication and role-based functionality are not yet implemented.

## 14. Current Implementation Notes

- Incident analysis uses Groq AI.
- Knowledge retrieval and troubleshooting use predefined rules and data.
- Some automation actions are simulated rather than fully executed.
- Printer spooler restart is implemented using Windows commands.
- VPN restart is not yet configured.
- Notification messages are generated but are not currently delivered through email or SMS.
- The Flutter prototype needs authentication and a configurable backend URL before full integration.

## 15. Testing

The project includes an application launcher in `tests/run_app.py`, which starts FastAPI and Streamlit.

Automated unit and integration test coverage is a future improvement.

## 16. Deployment

The backend API has been successfully deployed on Render.

Deployment configuration:
- Python version: 3.13
- Root directory: `backend`
- Build command: `pip install -r requirements.txt`

The deployed backend requires correctly configured environment variables and database connectivity.

The Streamlit frontend requires separate deployment configuration and an updated API URL to connect to the cloud backend.
## 17. Future Enhancements

- Complete mobile authentication and integration.
- Dynamic Support Engineer management.
- Email and SMS notifications.
- SLA monitoring.
- Advanced analytics and reporting.
- Expanded automated remediation.
- Automated unit and integration testing.
- Improved production security and deployment configuration.

## 18. Documentation

Additional project documents are available in the `docs/` directory:

- `architecture.docx`
- `Project_Report.docx`
- `workflow.docx`

## 19. Conclusion

The Enterprise Agentic AI Service Desk demonstrates how AI-powered incident analysis, automated troubleshooting, ticket management, and role-based dashboards can improve IT support workflows.

The project provides a foundation for building an intelligent and scalable enterprise IT service management platform.
