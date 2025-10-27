"""Camada de acesso a dados do agente AIDO."""

from __future__ import annotations

import re
import unicodedata
from pathlib import Path
from typing import List, Optional

from sqlalchemy import Select, select
from sqlalchemy.exc import IntegrityError

try:  # Support execution both as package (agent.repository) and script (repository)
    from .database import Area, Asset, Manual, Project, session_scope
except ImportError:  # pragma: no cover - fallback for direct execution
    from database import Area, Asset, Manual, Project, session_scope


def _slugify(value: str) -> str:
    normalized = unicodedata.normalize("NFKD", value.strip())
    value = "".join(ch for ch in normalized if not unicodedata.combining(ch)).lower()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-") or "item"


def _detach(instance, session):
    session.flush()
    session.refresh(instance)
    session.expunge(instance)
    return instance


# ---------------------------------------------------------------------------
# Áreas
# ---------------------------------------------------------------------------


def create_area(name: str, slug: Optional[str] = None, is_default: bool = False) -> Area:
    with session_scope() as session:
        area = Area(name=name.strip(), slug=slug or _slugify(name), is_default=is_default)
        session.add(area)
        return _detach(area, session)


def list_areas() -> List[Area]:
    with session_scope() as session:
        stmt: Select[Area] = select(Area).order_by(Area.name.asc())
        result = session.execute(stmt)
        areas = result.scalars().all()
        for area in areas:
            session.expunge(area)
        return areas


def get_area(area_id: int) -> Optional[Area]:
    with session_scope() as session:
        result = session.execute(select(Area).where(Area.id == area_id))
        area = result.scalar_one_or_none()
        if area is not None:
            session.expunge(area)
        return area


def get_default_area() -> Area:
    with session_scope() as session:
        result = session.execute(select(Area).where(Area.is_default.is_(True)))
        area = result.scalar_one_or_none()
        if area is not None:
            session.expunge(area)
            return area

        area = Area(name="Geral", slug="geral", is_default=True)
        session.add(area)
        return _detach(area, session)


# ---------------------------------------------------------------------------
# Projetos
# ---------------------------------------------------------------------------


def list_projects(area_id: Optional[int] = None) -> List[Project]:
    with session_scope() as session:
        stmt: Select[Project] = select(Project).order_by(Project.created_at.desc())
        if area_id is not None:
            stmt = stmt.where(Project.area_id == area_id)
        result = session.execute(stmt)
        projects = result.scalars().all()
        for project in projects:
            session.expunge(project)
        return projects


def get_project(project_id: int) -> Optional[Project]:
    with session_scope() as session:
        result = session.execute(select(Project).where(Project.id == project_id))
        project = result.scalar_one_or_none()
        if project is not None:
            session.expunge(project)
        return project


def create_project(area_id: int, name: str, description: Optional[str] = None) -> Project:
    with session_scope() as session:
        project = Project(area_id=area_id, name=name.strip(), description=description)
        session.add(project)
        try:
            return _detach(project, session)
        except IntegrityError:
            session.rollback()
            raise


# ---------------------------------------------------------------------------
# Assets
# ---------------------------------------------------------------------------


def create_asset(
    project_id: int,
    original_name: str,
    stored_name: str,
    stored_path: Path | str,
    mime_type: Optional[str],
    size_bytes: Optional[int],
) -> Asset:
    with session_scope() as session:
        asset = Asset(
            project_id=project_id,
            original_name=original_name,
            stored_name=stored_name,
            stored_path=str(stored_path),
            mime_type=mime_type,
            size_bytes=size_bytes,
        )
        session.add(asset)
        return _detach(asset, session)


def list_assets(project_id: int) -> List[Asset]:
    with session_scope() as session:
        stmt: Select[Asset] = select(Asset).where(Asset.project_id == project_id).order_by(Asset.created_at.desc())
        result = session.execute(stmt)
        assets = result.scalars().all()
        for asset in assets:
            session.expunge(asset)
        return assets


def get_asset(asset_id: int) -> Optional[Asset]:
    with session_scope() as session:
        result = session.execute(select(Asset).where(Asset.id == asset_id))
        asset = result.scalar_one_or_none()
        if asset:
            session.expunge(asset)
        return asset


# ---------------------------------------------------------------------------
# Manuais
# ---------------------------------------------------------------------------


def get_manual(manual_id: int) -> Optional[Manual]:
    with session_scope() as session:
        result = session.execute(select(Manual).where(Manual.id == manual_id))
        manual = result.scalar_one_or_none()
        if manual:
            session.expunge(manual)
        return manual


def get_manual_by_project(project_id: int) -> Optional[Manual]:
    with session_scope() as session:
        result = session.execute(select(Manual).where(Manual.project_id == project_id))
        manual = result.scalar_one_or_none()
        if manual:
            session.expunge(manual)
        return manual


def create_manual(
    project_id: int,
    content: str,
    *,
    format: str = "markdown",
    source_asset_id: Optional[int] = None,
) -> Manual:
    with session_scope() as session:
        manual = Manual(
            project_id=project_id,
            content=content,
            format=format,
            source_asset_id=source_asset_id,
        )
        session.add(manual)
        return _detach(manual, session)


def update_manual(manual_id: int, content: str) -> Manual:
    with session_scope() as session:
        manual = session.get(Manual, manual_id)
        if manual is None:
            raise ValueError(f"Manual {manual_id} não encontrado.")
        manual.content = content
        return _detach(manual, session)


def get_or_create_manual(project_id: int) -> Manual:
    manual = get_manual_by_project(project_id)
    if manual:
        return manual
    return create_manual(project_id=project_id, content="")
