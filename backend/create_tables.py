
from sqlalchemy import text
from database.db import engine, Base

from models.ticket import Ticket
from models.ticket_history import TicketHistory


# Create tickets and ticket_history tables
Base.metadata.create_all(bind=engine)


# Add missing columns to tickets table
with engine.begin() as connection:

    connection.execute(text("""
        ALTER TABLE tickets
        ADD COLUMN IF NOT EXISTS employee_username VARCHAR
    """))

    connection.execute(text("""
        ALTER TABLE tickets
        ADD COLUMN IF NOT EXISTS assigned_engineer VARCHAR
    """))


# Create users table
with engine.begin() as connection:

    connection.execute(text("""
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            username VARCHAR NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            role VARCHAR NOT NULL,
            is_active BOOLEAN DEFAULT TRUE,
            created_at TIMESTAMP WITHOUT TIME ZONE
                DEFAULT CURRENT_TIMESTAMP
        )
    """))


print("All three database tables are ready!")
