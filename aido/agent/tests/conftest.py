from __future__ import annotations

from collections.abc import Generator, Iterator
from importlib import reload

import pytest
from fastapi.testclient import TestClient

import database


@pytest.fixture(autouse=True)
def _configure_test_database(tmp_path) -> Iterator[None]:
    """
    Reconfigura o banco para cada teste utilizando um arquivo SQLite temporário.

    Cada caso de teste opera sobre um arquivo novo para evitar interferência de estado.
    """
    db_path = tmp_path / "test.db"
    database.configure_engine(f"sqlite:///{db_path}")
    database.init_db()
    try:
        yield
    finally:
        database.Base.metadata.drop_all(bind=database.get_engine())


@pytest.fixture
def session() -> Generator:
    """Fornece uma sessão crua do SQLAlchemy para cenários específicos."""
    session = database.get_session()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture
def api_client(tmp_path, monkeypatch) -> TestClient:
    """Instancia o TestClient com um diretório de upload isolado."""
    upload_root = tmp_path / "uploads"
    upload_root.mkdir(parents=True, exist_ok=True)

    monkeypatch.setenv("UPLOAD_ROOT", str(upload_root))
    monkeypatch.setenv("ALLOWED_ORIGINS", "http://localhost:3000")
    monkeypatch.setenv("AIDO_SKIP_ORCHESTRATOR", "true")
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{tmp_path/'api_primary.db'}")

    import agent.agent as agent_module

    reload(agent_module)
    from agents.aido_orchestrator.controller import VideoProcessingState
    from agents.aido_orchestrator.service import pipeline

    pipeline.state = VideoProcessingState()
    database.configure_engine(f"sqlite:///{tmp_path/'api.db'}")
    database.init_db()
    return TestClient(agent_module.app)
