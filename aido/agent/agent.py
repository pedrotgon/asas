"""Ponto de entrada principal para o servidor do agente AIDO."""

from __future__ import annotations

import os
from typing import Optional

from fastapi import FastAPI

try:
    from . import database
    from .api.routes import router as rest_router
except ImportError:  # pragma: no cover - fallback for direct execution from package root
    import database  # type: ignore
    from api.routes import router as rest_router  # type: ignore

SKIP_ORCHESTRATOR = os.getenv("AIDO_SKIP_ORCHESTRATOR", "false").lower() == "true"

if not SKIP_ORCHESTRATOR:
    try:
        from ag_ui_adk import add_adk_fastapi_endpoint  # type: ignore
        from agent.agents.aido_orchestrator.agent import create_aido_orchestrator  # type: ignore
    except ImportError:
        from ag_ui_adk import add_adk_fastapi_endpoint  # type: ignore
        from agents.aido_orchestrator.agent import create_aido_orchestrator  # type: ignore
else:  # pragma: no cover - caminho somente usado em testes
    add_adk_fastapi_endpoint = None  # type: ignore
    create_aido_orchestrator = None  # type: ignore

# Garante que o engine está configurado antes de criar tabelas
database.configure_engine()
database.init_db()

app = FastAPI(
    title="AIDO Agent Server",
    description="Servidor para o agente AIDO e seus sub-agentes.",
    version="1.0.0",
)

app.include_router(rest_router)

aido_agent: Optional[object] = None
if not SKIP_ORCHESTRATOR and create_aido_orchestrator is not None:
    aido_agent = create_aido_orchestrator()
    add_adk_fastapi_endpoint(
        app=app,
        agent=aido_agent,
        path="/api/copilotkit",
        app_name=os.getenv("AIDO_APP_NAME", "aido_app"),
        user_id=os.getenv("AIDO_USER_ID", "default_user"),
    )


@app.get("/health", tags=["Management"])
async def health_check():
    """Endpoint de verificação de saúde."""
    return {
        "status": "healthy",
        "agent_name": getattr(aido_agent, "name", "offline"),
    }
