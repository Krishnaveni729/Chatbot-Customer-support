from pydantic import BaseModel

class TicketBase(BaseModel):
    customer_name: str
    subject: str
    description: str

class TicketCreate(TicketBase):
    pass

class TicketUpdate(BaseModel):
    status: str | None = None
    agent_response: str | None = None

class TicketResponse(TicketBase):
    id: int
    status: str
    agent_response: str | None = None

    class Config:
        from_attributes = True  # ✅ Fix for Pydantic v2
