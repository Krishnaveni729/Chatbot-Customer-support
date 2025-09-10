from sqlalchemy import Column, Integer, String, Text
from .db import Base



class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String, index=True)
    subject = Column(String, index=True)
    description = Column(Text)
    status = Column(String, default="open")
    agent_response = Column(Text, nullable=True)
