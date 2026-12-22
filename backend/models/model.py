from uuid import uuid4
from database.database import BASE
from sqlalchemy import Column, Integer, String, ForeignKey, Boolean, Text, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime, timezone

naive_utc = datetime.now(timezone.utc).replace(tzinfo=None)


class Users(BASE):
    __tablename__ = "users"
    id = Column(UUID(as_uuid=True), default=uuid4, primary_key=True)
    name = Column(String(150), nullable=False)
    email = Column(String(150), nullable=False)
    password = Column(String(255))
    google_id = Column(String(255), uique=True, index=True)
    is_verified = Column(Boolean, default=False)
    picture = Column(Text)
    created_at = Column(DateTime, default=naive_utc)

    refresh_tokens = relationship(
        "RefreshTokens", back_populates="user", cascade="all, delete-orphan"
    )
    docs = relationship(
        "Documents", back_populates="user", cascade="all, delete-orphan"
    )


class RefreshTokens(BASE):
    __tablename__ = "refresh_tokens"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    refresh_token = Column(String(64), nullable=False, unique=True, indxe=True)
    user_id = Column(
        UUID(as_uuid=True), ForeignKey("users.id"), nullable=False, index=True
    )
    expires_at = Column(DateTime, nullable=False)
    created_at = Column(DateTime, naive_utc)
    revoked = Column(Boolean, default=False)

    user = relationship("Users", back_populates="refresh_tokens")
