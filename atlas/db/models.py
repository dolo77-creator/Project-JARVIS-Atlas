"""
Project JARVIS

Atlas ORM Models
"""

from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
from sqlalchemy import func

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from .base import Base


# --------------------------------------------------
# Projects
# --------------------------------------------------


class Project(Base):

    __tablename__ = "projects"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
    )

    name: Mapped[str] = mapped_column(Text)

    description: Mapped[str] = mapped_column(
        Text,
        default="",
    )

    created_at: Mapped[DateTime] = mapped_column(
        DateTime,
        server_default=func.now(),
    )


# --------------------------------------------------
# Knowledge
# --------------------------------------------------


class Knowledge(Base):

    __tablename__ = "knowledge"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
    )

    category: Mapped[str] = mapped_column(Text)

    key: Mapped[str] = mapped_column(Text)

    value: Mapped[str] = mapped_column(Text)

    created_at: Mapped[DateTime] = mapped_column(
        DateTime,
        server_default=func.now(),
    )


# --------------------------------------------------
# Decisions
# --------------------------------------------------


class Decision(Base):

    __tablename__ = "decisions"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
    )

    title: Mapped[str] = mapped_column(Text)

    rationale: Mapped[str] = mapped_column(Text)

    created_at: Mapped[DateTime] = mapped_column(
        DateTime,
        server_default=func.now(),
    )


# --------------------------------------------------
# Conversations
# --------------------------------------------------


class Conversation(Base):

    __tablename__ = "conversations"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
    )

    speaker: Mapped[str] = mapped_column(Text)

    message: Mapped[str] = mapped_column(Text)

    created_at: Mapped[DateTime] = mapped_column(
        DateTime,
        server_default=func.now(),
    )