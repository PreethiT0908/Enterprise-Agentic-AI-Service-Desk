# Enterprise Agentic AI Service Desk

An AI-powered IT Service Desk that automates incident analysis, troubleshooting, ticket creation, and support-team routing using multiple intelligent agents.

**Live Application:** https://enterprise-agentic-ai-service-desk-5.onrender.com

**Backend API:** https://enterprise-agentic-ai-service-desk-4.onrender.com

**API Documentation:** https://enterprise-agentic-ai-service-desk-4.onrender.com/docs

---

## 1. Project Overview

The **Enterprise Agentic AI Service Desk** is an intelligent IT support platform designed to simplify and automate IT incident management.

The system uses multiple AI agents and rule-based components to analyze IT problems, retrieve knowledge-base solutions, perform troubleshooting, attempt automated remediation, and create support tickets when issues remain unresolved.

It provides separate role-based dashboards for:

- Admin
- Employee
- Support Engineer

The application uses FastAPI for backend services, Streamlit for the web interface, PostgreSQL for database management, and Groq AI for intelligent incident analysis.

## 2. Problem Statement

Traditional IT support systems depend heavily on manual incident handling. This can increase response times, operational costs, and the workload of IT support teams.

Common IT issues include:

- VPN connectivity problems.
- WiFi and network failures.
- Printer issues.
- Password-related problems.
- Email and server issues.
- Hardware and laptop performance problems.

This project aims to reduce repetitive support work through an intelligent agent-based incident management workflow.

## 3. Project Objectives

- Automate IT incident analysis.
- Identify incident categories and urgency.
- Retrieve relevant solutions from a knowledge base.
- Provide troubleshooting steps.
- Attempt automated remediation.
- Create tickets for unresolved incidents.
- Route tickets to appropriate support teams.
- Allow Support Engineers to manage assigned tickets.
- Maintain ticket status history.
- Provide role-based dashboards.
- Store incident and ticket information in PostgreSQL.
- Improve IT support efficiency through AI-powered automation.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI | REST API development |
| Streamlit | Web dashboards |
| Flutter and Dart | Mobile application prototype |
| PostgreSQL | Database management |
| SQLAlchemy | Database connectivity |
| Groq AI | AI-powered incident analysis |
| Uvicorn | ASGI application server |
| JWT | Authentication |
| Pandas | Dashboard data handling |
| Requests | HTTP communication |
| Git and GitHub | Version control |
| Render | Cloud deployment |

## 5. System Architecture

The application follows an agent-based architecture in which multiple agents work together to process IT incidents.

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
          +----------+-----------+
          |          |           |
          v          v           v
      Incident    Knowledge   Troubleshooting
       Agent       Agent         Agent
          |          |           |
          +----------+-----------+
                     |
                     v
              Automation Agent
                     |
                     v
               Decision Agent
                     |
              +------+------+
              |             |
           Resolved      Unresolved
              |             |
              v             v
           Complete    Ticket Creation
                            |
                            v
                      Routing Agent
                            |
                            v
                      Support Team
                            |
                            v
                      PostgreSQL
                            |
                            v
                    Notification Agent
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

The project uses multiple intelligent agents and supporting components to process IT incidents.

### 1. Incident Agent
- Uses Groq AI to analyze employee incident descriptions.
- Identifies incident category and affected device.
- Determines urgency.
- Generates a structured incident summary.

### 2. Validation Agent
- Validates incident descriptions.
- Checks whether the submitted problem contains meaningful information.
- Rejects invalid incident requests.

### 3. Knowledge Agent
- Retrieves relevant solutions from the predefined knowledge base.
- Provides recommended solutions for different IT problems.
- Supports categories such as Hardware, VPN, Printer, WiFi, Network and Email.

### 4. Troubleshooting Agent
- Provides step-by-step troubleshooting instructions.
- Helps employees identify possible causes.
- Recommends appropriate troubleshooting actions.

### 5. Automation Agent
- Attempts available automated remediation actions.
- Executes configured actions where supported.
- Reports whether an automation attempt succeeds or fails.

### 6. Decision Agent
- Evaluates the incident processing results.
- Determines whether the issue is resolved.
- Decides whether a support ticket should be created.

### 7. Ticket Agent
- Creates tickets for unresolved incidents.
- Generates unique ticket IDs.
- Stores incident details in PostgreSQL.

### 8. Routing Agent
- Routes tickets to appropriate support teams.
- Helps organize incident assignments.

### Notification Agent
- Generates notification messages after ticket creation.
- Provides ticket creation information to the workflow.

## 8. Main Features

### Employee Dashboard

- Secure employee login.
- Submit new IT incidents.
- View AI workflow results.
- Track personal incidents.
- View ticket priority and status.
- View assigned support team and engineer.
- Access incident history.

### Support Engineer Dashboard

- Secure Support Engineer login.
- View assigned tickets.
- Search tickets by ID.
- Filter tickets by status.
- View complete ticket details.
- Update ticket status.
- View ticket status history.

### Admin Dashboard

- Secure Admin login.
- View all employee tickets.
- Monitor ticket statistics.
- Search and filter tickets.
- Assign tickets to Support Engineers.
- Monitor incident progress.
- View ticket status history.

### Authentication and Security

- JWT-based authentication.
- Password hashing.
- Role-based access control.
- Protected API endpoints.
- Secure password creation.
- Environment-based configuration for sensitive credentials.

## 9. API Endpoints

### Local Development

Base URL:

```text
http://127.0.0.1:8000
```

### Production Backend

```text
https://enterprise-agentic-ai-service-desk-4.onrender.com
```

### API Endpoint Reference

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/v1/login` | User login |
| POST | `/api/v1/incidents/` | Submit an incident |
| GET | `/api/v1/tickets` | Retrieve permitted tickets |
| PUT | `/api/v1/tickets/{ticket_id}/assign` | Assign an engineer |
| PUT | `/api/v1/tickets/{ticket_id}/status` | Update ticket status |
| GET | `/api/v1/ticket-history` | Retrieve permitted ticket history |

### Swagger API Documentation

Local:

```text
http://127.0.0.1:8000/docs
```

Production:

https://enterprise-agentic-ai-service-desk-4.onrender.com/docs

## 10. Database Design

PostgreSQL is used to store and manage application information.

### Main Database Tables

**1. users**

Stores:
- Username.
- Password hash.
- User role.
- Account information.

**2. tickets**

Stores:
- Ticket ID.
- Incident category.
- Priority.
- Status.
- Incident summary.
- Assigned team.
- Employee username.
- Assigned Support Engineer.

**3. ticket_history**

Stores:
- Ticket ID.
- Previous status.
- New status.
- Status change timestamp.

### Ticket Lifecycle

```text
OPEN
  |
  v
IN_PROGRESS
  |
  v
RESOLVED
  |
  v
CLOSED
```

The system maintains ticket status history to track incident progress.

## 11. Installation and Setup

### Prerequisites

Install the following software:

- Python 3.13
- PostgreSQL
- Git
- Flutter SDK (for mobile development)

### Step 1: Clone the Repository

```bash
git clone https://github.com/PreethiT0908/Enterprise-Agentic-AI-Service-Desk.git
```

Navigate into the project:

```bash
cd Enterprise-Agentic-AI-Service-Desk
```

### Step 2: Install Frontend Dependencies

From the project root:

```bash
python -m pip install -r requirements.txt
```

### Step 3: Install Backend Dependencies

```bash
cd backend
python -m pip install -r requirements.txt
```

Return to the project root:

```bash
cd ..
```

### Step 4: Configure Environment Variables

Create a `.env` file inside the `backend` directory.

Add the following configuration:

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

Replace the example values with your own configuration.

**Important:** Never upload actual passwords, API keys, database credentials, or JWT secrets to GitHub.

### Step 5: Create Database Tables

From the project root:

```bash
cd backend
python create_tables.py
```

### Step 6: Create Application Users

```bash
python create_users.py
```

The script prompts for passwords securely.

## 12. Running the Application Locally

The backend and frontend should run in separate terminals.

### Start the Backend

Open the first terminal:

```bash
cd backend
uvicorn main:app --reload
```

The backend API runs at:

```text
http://127.0.0.1:8000
```

### Start the Frontend

Open a second terminal:

```bash
cd frontend
streamlit run login.py
```

Open the Streamlit URL displayed in the terminal.

The FastAPI Swagger documentation is available at:

```text
http://127.0.0.1:8000/docs
```

## 13. Mobile Application

The project includes a Flutter mobile application prototype.

### Current Capabilities

- Enter an IT issue.
- Validate empty descriptions.
- Submit an incident through HTTP.
- Display backend responses.
- Display connection errors.

### Future Mobile Improvements

- Mobile authentication.
- Role-based functionality.
- Configurable backend URL.
- Complete integration with the deployed backend.

## 14. Current Implementation Notes

- Incident analysis uses Groq AI.
- Knowledge retrieval and troubleshooting use predefined rules and data.
- Some automation actions are simulated rather than fully executed.
- Printer spooler restart is implemented using Windows commands.
- VPN restart is not yet configured.
- Notification messages are generated but are not currently delivered through email or SMS.
- The Flutter prototype needs authentication and a configurable backend URL before full integration.

## 15. Testing

The application has been tested locally and on the deployed Render environment.

### Functional Testing

The following functionality has been verified:

- Employee authentication.
- Support Engineer authentication.
- Admin authentication.
- Incident submission.
- AI-powered incident analysis.
- Hardware incident classification.
- Knowledge-base retrieval.
- Troubleshooting recommendations.
- Ticket creation.
- Support Engineer assignment.
- Ticket status updates.
- Ticket history tracking.
- PostgreSQL data storage.
- Role-based dashboard access.

### Dashboard Testing

**Employee Dashboard**
- Displays personal incidents.
- Shows ticket details and status.
- Displays assigned Support Engineer.

**Support Engineer Dashboard**
- Displays assigned tickets.
- Shows ticket details.
- Supports ticket status management.
- Displays ticket history.

**Admin Dashboard**
- Displays all employee tickets.
- Shows ticket statistics.
- Supports ticket assignment.
- Displays ticket history.

### Verified Ticket Examples

| Ticket ID | Category | Priority | Final Status |
|---|---|---|---|
| INC-5324 | Hardware | High | RESOLVED |
| INC-2929 | Hardware | High | RESOLVED |

Both tickets were successfully tracked through their status changes, and the changes were recorded in the PostgreSQL ticket history table.

The project includes an application launcher in `tests/run_app.py`, which starts FastAPI and Streamlit.

Automated unit and integration test coverage remains a future improvement.

## 16. Deployment

The Enterprise Agentic AI Service Desk is successfully deployed on **Render** using separate frontend and backend services with a PostgreSQL cloud database.

### 16.1 Live Application URLs

| Component | Deployment URL |
|---|---|
| Frontend (Streamlit) | https://enterprise-agentic-ai-service-desk-5.onrender.com |
| Backend (FastAPI) | https://enterprise-agentic-ai-service-desk-4.onrender.com |
| API Documentation (Swagger) | https://enterprise-agentic-ai-service-desk-4.onrender.com/docs |

### 16.2 Deployment Platform

Render is used to deploy and host the application.

The deployment consists of:

- Streamlit frontend service.
- FastAPI backend service.
- PostgreSQL cloud database.

### 16.3 Backend Deployment Configuration

| Configuration | Value |
|---|---|
| Platform | Render |
| Runtime | Python 3.13 |
| Root Directory | `backend` |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `uvicorn main:app --host 0.0.0.0 --port $PORT` |

The backend provides REST API endpoints for authentication, incident processing, ticket management, engineer assignment, and ticket status history.

### 16.4 Frontend Deployment Configuration

| Configuration | Value |
|---|---|
| Platform | Render |
| Framework | Streamlit |
| Root Directory | `frontend` |
| Build Command | `pip install -r ../requirements.txt` |
| Start Command | `streamlit run login.py --server.address 0.0.0.0 --server.port $PORT` |

The frontend communicates with the deployed FastAPI backend through its cloud API URL.

### 16.5 Database Deployment

The application uses a PostgreSQL database hosted on Render.

The main database tables are:

- `users` – Stores application user accounts, roles, and password hashes.
- `tickets` – Stores employee incidents and ticket information.
- `ticket_history` – Maintains ticket status changes and timestamps.

Database credentials and application secrets are configured through Render environment variables and are not stored in the public GitHub repository.

### 16.6 Live Application Testing

The deployed application was tested successfully with three user roles:

**Employee**
- Login and authentication.
- Submit and track IT incidents.
- View personal incident history.
- View ticket assignments and status.

**Support Engineer**
- Login and authentication.
- View assigned support tickets.
- Search and filter tickets.
- Update ticket status.
- View ticket details and history.

**Admin**
- Login and authentication.
- View all employee tickets.
- Monitor ticket statistics.
- Search and filter tickets.
- Assign tickets to Support Engineers.
- View ticket status history.

### 16.7 Deployment Status

Both frontend and backend services are successfully deployed and operational on Render.

The application has been tested with Admin, Employee, and Support Engineer accounts. Ticket creation, engineer assignment, status updates, and database history tracking have been verified.

**Note:** Render free services may spin down after inactivity. The first request after an idle period may take additional time to respond.

## 17. Future Enhancements

- Complete mobile authentication and integration.
- Dynamic Support Engineer management.
- Email and SMS notifications.
- SLA monitoring.
- Advanced analytics and reporting.
- Expanded automated remediation.
- Automated unit and integration testing.
- Improved production security.
- Enhanced incident classification.
- Additional AI-powered troubleshooting capabilities.

## 18. Documentation

Additional project documents are available in the `docs/` directory:

- `architecture.docx` – System architecture documentation.
- `Project_Report.docx` – Detailed project report.
- `workflow.docx` – Application workflow documentation.

## 19. Conclusion

The Enterprise Agentic AI Service Desk demonstrates how AI-powered incident analysis, automated troubleshooting, ticket management, and role-based dashboards can improve IT support workflows.

By combining multiple intelligent agents with FastAPI, Streamlit, PostgreSQL, and Groq AI, the project provides an integrated platform for handling IT incidents.

The application has been deployed on Render and tested with Admin, Employee, and Support Engineer roles.

The project provides a foundation for building an intelligent and scalable enterprise IT service management platform.

---

**Project:** Enterprise Agentic AI Service Desk

**Repository:** https://github.com/PreethiT0908/Enterprise-Agentic-AI-Service-Desk

**Frontend:** https://enterprise-agentic-ai-service-desk-5.onrender.com

**Backend:** https://enterprise-agentic-ai-service-desk-4.onrender.com