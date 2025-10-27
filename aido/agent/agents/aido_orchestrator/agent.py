from __future__ import annotations

from pathlib import Path
from typing import Any, Dict

from google.adk.agents import Agent, LlmAgent
from google.adk.tools import FunctionTool

try:
    from ... import repository
except ImportError:  # pragma: no cover - fallback
    import repository  # type: ignore

from .service import pipeline
from ..manual_writer_agent import create_manual_writer_agent

manual_writer_agent = create_manual_writer_agent()


def analyze_uploaded_asset(payload: Dict[str, Any]) -> Dict[str, Any]:
    file_path = payload.get("file_path")
    if not file_path:
        raise ValueError("file_path is required")
    file_name = payload.get("file_name") or Path(file_path).name
    project_id = payload.get("project_id")
    return pipeline.handle_local_asset(file_path, file_name, project_id=project_id)


def confirm_transcription(_: Dict[str, Any] | None = None) -> Dict[str, Any]:
    return pipeline.confirm_transcription()


def generate_manual_from_transcription(_: Dict[str, Any] | None = None) -> Dict[str, Any]:
    if not pipeline.state.transcription_text:
        raise RuntimeError("Nenhuma transcricao disponivel para gerar manual.")
    response = manual_writer_agent.run(user_input=pipeline.state.transcription_text)\n    pipeline.state.manual_content = response.content\n    pipeline.state.status = "completed"\n    pipeline.state.progress = 1.0\n    project_id = pipeline.state.current_project_id\n    if project_id is not None:\n        manual = repository.get_or_create_manual(project_id)\n        repository.update_manual(manual.id, response.content)\n    return {
        "status": "completed",
        "manual_content": response.content,
    }


def create_aido_orchestrator() -> Agent:
    return LlmAgent(
        name="aido_orchestrator",
        model="gemini-1.5-pro-001",
        description="Orquestrador principal do AIDO.",
        instruction=(
            "Gerencie o fluxo de transcricao HITL. Primeiro chame analyze_uploaded_asset para gerar o "
            "relatorio e solicitar confirmacao. Quando receber a sinalizacao do usuario, use "
            "confirm_transcription e por fim gere o manual com generate_manual_from_transcription."
        ),
        tools=[
            FunctionTool(analyze_uploaded_asset),
            FunctionTool(confirm_transcription),
            FunctionTool(generate_manual_from_transcription),
        ],
    )





