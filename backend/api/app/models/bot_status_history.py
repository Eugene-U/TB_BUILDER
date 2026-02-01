from sqlalchemy import Column, text, ForeignKey, Enum, String, TIMESTAMP
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.models.base import Base
import enum

class BotStatusEnum(enum.Enum):
    CREATED = "CREATED"
    ACTIVE = "ACTIVE"
    STOPPED = "STOPPED"
    ERROR = "ERROR"

class BotStatusHistory(Base):
    __tablename__ = "bot_status_history"

    id = Column(UUID(as_uuid=True), primary_key=True, server_default=text("gen_random_uuid()"))
    bot_id = Column(UUID(as_uuid=True), ForeignKey("bots.id", ondelete="CASCADE"), nullable=False, index=True)
    status = Column(Enum(BotStatusEnum), nullable=False)
    reason = Column(String(1000))
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now(), nullable=False)
