from sqlalchemy import Column, text, BigInteger, String, Boolean, TIMESTAMP, CheckConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.models.base import Base

class Bot(Base):
    __tablename__ = "bots"

    id = Column(UUID(as_uuid=True), primary_key=True, server_default=text("gen_random_uuid()"))
    telegram_bot_id = Column(BigInteger, nullable=False, unique=True, index=True)
    username = Column(String(100), nullable=False)
    display_name = Column(String(255), nullable=False)
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(TIMESTAMP(timezone=True), server_default=func.now(), nullable=False)

    __table_args__ = (
        CheckConstraint("length(trim(username)) > 0", name="ck_username_non_empty"),
        CheckConstraint("length(trim(display_name)) > 0", name="ck_display_name_non_empty"),
    )