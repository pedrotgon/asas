from __future__ import annotations

import os
import uuid
from pathlib import Path
from typing import Any, Dict, List, Optional

from fastapi import APIRouter, File, HTTPException, UploadFile, Response, status
from pydantic import BaseModel, ConfigDict, Field

try:
    from .. import repository
    from ..agents.aido_orchestrator.service import pipeline as orchestrator_pipeline
except ImportError:  # pragma: no cover - fallback for direct execution
    import repository  # type: ignore
    from agents.aido_orchestrator.service import pipeline as orchestrator_pipeline  # type: ignore

UPLOAD_ROOT = Path(os.getenv("UPLOAD_ROOT", Path.cwd() / "uploads"))
UPLOAD_ROOT.mkdir(parents=True, exist_ok=True)

router = APIRouter()


class AreaResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    slug: str
    created_at: str
    updated_at: str


class ProjectResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: Optional[str]
    area_id: int
    created_at: str
    updated_at: str


class AssetResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    project_id: int
    original_name: str
    stored_name: str
    stored_path: str
    mime_type: Optional[str] = None
    size_bytes: Optional[int] = None
    created_at: str
    updated_at: str
    pipeline_command: Optional[Dict[str, Any]] = None


class ManualResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    project_id: int
    content: str
    format: str
    updated_at: str


class ProjectPayload(BaseModel):
    name: str = Field(..., min_length=1)
    description: Optional[str] = None
    area_id: Optional[int] = None


class ManualPayload(BaseModel):
    content: str = Field(..., min_length=1)

def _serialize_area(area) -> AreaResponse:
    return AreaResponse(
        id=area.id,
        name=area.name,
        slug=area.slug,
        created_at=area.created_at.isoformat(),
        updated_at=area.updated_at.isoformat(),
    )


def _serialize_project(project) -> ProjectResponse:
    return ProjectResponse(
        id=project.id,
        name=project.name,
        description=project.description,
        area_id=project.area_id,
        created_at=project.created_at.isoformat(),
        updated_at=project.updated_at.isoformat(),
    )


def _serialize_asset(asset) -> AssetResponse:
    return AssetResponse(
        id=asset.id,
        project_id=asset.project_id,
        original_name=asset.original_name,
        stored_name=asset.stored_name,
        stored_path=asset.stored_path,
        mime_type=asset.mime_type,
        size_bytes=asset.size_bytes,
        created_at=asset.created_at.isoformat(),
        updated_at=asset.updated_at.isoformat(),
        pipeline_command=None,
    )


def _serialize_pipeline_state() -> Dict[str, Any]:
    state = orchestrator_pipeline.state
    return {
        "status": state.status,
        "progress": state.progress,
        "analysis": state.analysis,
        "pending_asset_name": state.pending_asset_name,
        "transcription_text": state.transcription_text,
        "manual_content": state.manual_content,
        "last_error": state.last_error,
    }


def _serialize_manual(manual) -> ManualResponse:
    return ManualResponse(
        id=manual.id,
        project_id=manual.project_id,
        content=manual.content,
        format=manual.format,
        updated_at=manual.updated_at.isoformat(),
    )



@router.get("/areas", response_model=List[AreaResponse])
def list_areas():
    """Retorna a lista de áreas cadastradas."""
    areas = repository.list_areas()
    if not areas:
        default = repository.get_default_area()
        areas = [default]
    return [_serialize_area(area) for area in areas]


@router.get("/areas/{area_id}/projects", response_model=List[ProjectResponse])
def list_projects_by_area(area_id: int):
    area = repository.get_area(area_id)
    if area is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Area não encontrada.")
    projects = repository.list_projects(area_id=area_id)
    return [_serialize_project(project) for project in projects]


@router.get("/projects", response_model=List[ProjectResponse])
def list_projects(area_id: Optional[int] = None):
    if area_id is not None:
        area = repository.get_area(area_id)
        if area is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Area não encontrada.")
    projects = repository.list_projects(area_id=area_id)
    return [_serialize_project(project) for project in projects]


@router.post("/projects", response_model=ProjectResponse, status_code=status.HTTP_201_CREATED)
def create_project(payload: ProjectPayload):
    area_id = payload.area_id
    if area_id is not None:
        area = repository.get_area(area_id)
        if area is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Area não encontrada.")
    else:
        area = repository.get_default_area()
        area_id = area.id

    project = repository.create_project(area_id=area_id, name=payload.name, description=payload.description)
    return _serialize_project(project)


@router.get("/projects/{project_id}/assets", response_model=List[AssetResponse])
def list_assets(project_id: int):
    project = repository.get_project(project_id)
    if project is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Projeto não encontrado.")
    assets = repository.list_assets(project_id=project_id)
    return [_serialize_asset(asset) for asset in assets]


@router.post("/projects/{project_id}/assets", response_model=AssetResponse, status_code=status.HTTP_201_CREATED)
async def upload_asset(project_id: int, file: UploadFile = File(...)):
    project = repository.get_project(project_id)
    if project is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Projeto não encontrado.")

    extension = Path(file.filename or "").suffix
    stored_name = f"{uuid.uuid4().hex}{extension}"
    project_dir = UPLOAD_ROOT / str(project_id)
    project_dir.mkdir(parents=True, exist_ok=True)
    destination = project_dir / stored_name

    content = await file.read()
    destination.write_bytes(content)

    asset = repository.create_asset(
        project_id=project_id,
        original_name=file.filename or stored_name,
        stored_name=stored_name,
        stored_path=str(destination),
        mime_type=file.content_type,
        size_bytes=len(content),
    )
    pipeline_command = orchestrator_pipeline.handle_local_asset(str(destination), asset.original_name, project_id=project_id)
    response = _serialize_asset(asset)
    response.pipeline_command = pipeline_command
    return response








@router.get("/pipeline/state")
def get_pipeline_state() -> Dict[str, Any]:
    return _serialize_pipeline_state()


@router.post("/pipeline/confirm", response_model=Dict[str, Any])
def confirm_pipeline_transcription() -> Dict[str, Any]:
    try:
        return orchestrator_pipeline.confirm_transcription()
    except RuntimeError as exc:  # pragma: no cover - fluxo esperado em caso de falta de asset
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc))








@router.get("/projects/{project_id}/manual", response_model=ManualResponse)
def get_project_manual(project_id: int) -> ManualResponse:
    project = repository.get_project(project_id)
    if project is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Projeto nao encontrado.")
    manual = repository.get_or_create_manual(project_id)
    return _serialize_manual(manual)

@router.post("/projects/{project_id}/manual", response_model=ManualResponse)
def update_project_manual(project_id: int, payload: ManualPayload) -> ManualResponse:
    project = repository.get_project(project_id)
    if project is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Projeto nao encontrado.")
    manual = repository.get_or_create_manual(project_id)
    updated = repository.update_manual(manual.id, payload.content)
    return _serialize_manual(updated)

@router.get("/manuals/{manual_id}/download")
def download_manual(manual_id: int, format: str = "markdown") -> Response:
    manual = repository.get_manual(manual_id)
    if manual is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Manual nao encontrado.")
    if format not in {"markdown", "txt"}:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Formato nao suportado.")
    media_type = "text/plain" if format == "txt" else "text/markdown"
    extension = "txt" if format == "txt" else "md"
    filename = f"manual-{manual_id}.{extension}"
    return Response(
        content=manual.content or "",
        media_type=media_type,
        headers={"Content-Disposition": f"attachment; filename=\"{filename}\""},
    )
