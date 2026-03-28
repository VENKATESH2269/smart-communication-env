from pydantic import BaseModel

class MessageState(BaseModel):
    last_reply_days: int
    reply_rate: float
    message_seen: bool
    messages_sent: int