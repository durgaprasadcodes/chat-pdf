from datetime import datetime, timezone
from uuid import uuid4

from pgvector.sqlalchemy import Vector
from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import relationship

from database.database import BASE

EMBEDDING_DIM = 512  # Match your embedding model


def utc_now() -> datetime:
    return datetime.now(timezone.utc).replace(tzinfo=None)


class Users(BASE):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    name = Column(String(150), nullable=False)
    email = Column(String(150), nullable=False, unique=True, index=True)
    password = Column(String(255))
    google_id = Column(String(255), unique=True, index=True)
    is_verified = Column(Boolean, default=False, nullable=False)
    picture = Column(Text)
    created_at = Column(DateTime, default=utc_now, nullable=False)

    refresh_tokens = relationship(
        "RefreshTokens", back_populates="user", cascade="all, delete-orphan"
    )
    docs = relationship(
        "Documents", back_populates="user", cascade="all, delete-orphan"
    )


class RefreshTokens(BASE):
    __tablename__ = "refresh_tokens"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    refresh_token = Column(String(64), nullable=False, unique=True, index=True)
    user_id = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    expires_at = Column(DateTime, nullable=False)
    created_at = Column(DateTime, default=utc_now, nullable=False)
    revoked = Column(Boolean, default=False, nullable=False)

    user = relationship("Users", back_populates="refresh_tokens")


class Documents(BASE):
    __tablename__ = "docs"

    # Matches PGVectorStore's default column names
    langchain_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    content = Column(Text, nullable=False)
    embedding = Column(Vector(EMBEDDING_DIM), nullable=False)
    langchain_metadata = Column(JSONB, default=dict, nullable=False)

    # Your app-specific columns for Chat with PDF
    user_id = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    document_name = Column(String(200), nullable=False)
    created_at = Column(DateTime, default=utc_now, nullable=False)

    user = relationship("Users", back_populates="docs")
