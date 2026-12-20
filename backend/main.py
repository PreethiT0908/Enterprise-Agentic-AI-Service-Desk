from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.ticket_routes import router as ticket_router
from api.incident_routes import router as incident_router
from auth import router as auth_router


app = FastAPI(
    title="Enterprise AI Service Desk API"
)


# =========================
# CORS Configuration
# =========================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


# =========================
# Register Routers
# =========================

app.include_router(
    ticket_router,
    prefix="/api/v1"
)

app.include_router(
    incident_router,
    prefix="/api/v1"
)

app.include_router(
    auth_router
)


# =========================
# Home
# =========================

@app.get("/")
def home():
    return {
        "message": "Service Desk API Running"
    }