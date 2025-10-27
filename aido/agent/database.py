"""Infraestrutura de banco de dados para o agente AIDO."""

from __future__ import annotations

import os
from contextlib import contextmanager
from datetime import UTC, datetime
from typing import Generator, Optional

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    create_engine,
    func,
    text,
)
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

DEFAULT_DATABASE_URL = "postgresql://aido_user:password@localhost:5432/aido"

Base = declarative_base()

_engine = None
_SessionLocal: Optional[sessionmaker] = None


def _current_timestamp() -> datetime:
    return datetime.now(UTC)


class TimestampMixin:
    created_at = Column(
        DateTime,
        nullable=False,
        server_default=text("CURRENT_TIMESTAMP"),
        default=_current_timestamp,
    )
    updated_at = Column(
        DateTime,
        nullable=False,
        server_default=text("CURRENT_TIMESTAMP"),
        onupdate=_current_timestamp,
        default=_current_timestamp,
    )


class Area(Base, TimestampMixin):
    __tablename__ = "areas"

    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False, unique=True, index=True)
    slug = Column(String(255), nullable=False, unique=True, index=True)
    is_default = Column(Boolean, nullable=False, server_default=text("FALSE"), default=False)

    projects = relationship("Project", back_populates="area", cascade="all, delete-orphan")


class Project(Base, TimestampMixin):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False, index=True)
    description = Column(Text, nullable=True)
    area_id = Column(Integer, ForeignKey("areas.id"), nullable=False)

    area = relationship("Area", back_populates="projects")
    assets = relationship("Asset", back_populates="project", cascade="all, delete-orphan")
    manual = relationship(
        "Manual",
        back_populates="project",
        cascade="all, delete-orphan",
        uselist=False,
    )


class Asset(Base, TimestampMixin):
    __tablename__ = "assets"

    id = Column(Integer, primary_key=True)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False, index=True)
    original_name = Column(String(512), nullable=False)
    stored_name = Column(String(512), nullable=False, unique=True)
    stored_path = Column(String(1024), nullable=False)
    mime_type = Column(String(255), nullable=True)
    size_bytes = Column(Integer, nullable=True)

    project = relationship("Project", back_populates="assets")
    manual = relationship("Manual", back_populates="source_asset", uselist=False)


class Manual(Base, TimestampMixin):
    __tablename__ = "manuals"

    id = Column(Integer, primary_key=True)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False, unique=True, index=True)
    content = Column(Text, nullable=False, default="")
    format = Column(String(50), nullable=False, default="markdown")
    source_asset_id = Column(Integer, ForeignKey("assets.id"), nullable=True)

    project = relationship("Project", back_populates="manual")
    source_asset = relationship("Asset", back_populates="manual")


def configure_engine(database_url: Optional[str] = None):
    """Configura (ou reconfigura) o engine global usado pela aplica��ǜo."""
    global _engine, _SessionLocal

    url = database_url or os.getenv("DATABASE_URL") or DEFAULT_DATABASE_URL
    _engine = create_engine(url, future=True)
    _SessionLocal = sessionmaker(
        bind=_engine,
        autoflush=False,
        autocommit=False,
        expire_on_commit=False,
        future=True,
    )
    return _engine


def get_engine():
    """Retorna o engine configurado, inicializando-o caso necess��rio."""
    return _engine or configure_engine()


def get_session():
    """Cria uma nova sess��ǜo de banco."""
    if _SessionLocal is None:
        configure_engine()
    assert _SessionLocal is not None  # pragma: no cover - apenas para mypy
    return _SessionLocal()


@contextmanager
def session_scope() -> Generator:
    """Context manager para lidar com sess��ǜes garantindo commit/rollback."""
    session = get_session()
    try:
        yield session
        session.commit()
    except Exception:  # pragma: no cover - comportamento padr��o de rollback
        session.rollback()
        raise
    finally:
        session.close()


def init_db():
    """Cria todas as tabelas no banco de dados configurado."""
    engine = get_engine()
    Base.metadata.create_all(bind=engine)
