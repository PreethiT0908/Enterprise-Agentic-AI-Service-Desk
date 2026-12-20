
from sqlalchemy import Column, Integer, String

from database.db import Base


class Ticket(Base):

    __tablename__ = "tickets"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    ticket_id = Column(
        String,
        nullable=False
    )

    category = Column(
        String,
        nullable=False
    )

    priority = Column(
        String,
        nullable=False
    )

    status = Column(
        String,
        nullable=False
    )

    assigned_team = Column(
        String,
        nullable=True
    )

    summary = Column(
        String,
        nullable=False
    )

    employee_username = Column(
        String,
        nullable=True
    )

    assigned_engineer = Column(
        String,
        nullable=True
    )
