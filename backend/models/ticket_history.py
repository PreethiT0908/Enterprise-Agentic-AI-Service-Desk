from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from database.db import Base


class TicketHistory(Base):

    __tablename__ = "ticket_history"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    ticket_id = Column(
        String
    )

    old_status = Column(
        String
    )

    new_status = Column(
        String
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )