from pathlib import Path

import repository
from database import Manual


def test_create_and_list_areas():
    created = repository.create_area(name="Operacoes")
    assert created.id is not None
    assert created.name == "Operacoes"

    areas = repository.list_areas()
    assert len(areas) == 1
    assert areas[0].id == created.id
    assert areas[0].slug == "operacoes"


def test_get_default_area_creates_once():
    area = repository.get_default_area()
    assert area.is_default is True
    assert area.slug == "geral"

    area_again = repository.get_default_area()
    assert area_again.id == area.id


def test_create_project_associates_area():
    area = repository.create_area(name="Suporte")
    project = repository.create_project(area_id=area.id, name="Onboarding", description="Manual inicial")

    assert project.area_id == area.id
    assert project.name == "Onboarding"
    assert project.description == "Manual inicial"

    projects = repository.list_projects(area_id=area.id)
    assert [p.id for p in projects] == [project.id]


def test_list_projects_without_filter_returns_all():
    area_a = repository.create_area(name="Operacoes")
    area_b = repository.create_area(name="Financeiro")

    project_a = repository.create_project(area_id=area_a.id, name="Processos")
    project_b = repository.create_project(area_id=area_b.id, name="Auditoria")

    projects = repository.list_projects()
    assert {p.id for p in projects} == {project_a.id, project_b.id}


def test_create_and_list_assets(tmp_path):
    area = repository.create_area(name="Operacoes")
    project = repository.create_project(area_id=area.id, name="Processos")

    asset = repository.create_asset(
        project_id=project.id,
        original_name="video.mp4",
        stored_name="abc123.mp4",
        stored_path=Path(tmp_path / "uploads" / "abc123.mp4"),
        mime_type="video/mp4",
        size_bytes=1024,
    )

    assert asset.project_id == project.id
    assert asset.original_name == "video.mp4"
    assert asset.size_bytes == 1024

    assets = repository.list_assets(project_id=project.id)
    assert len(assets) == 1
    assert assets[0].id == asset.id
    assert Path(assets[0].stored_path).name == "abc123.mp4"


def test_create_and_update_manual():
    area = repository.create_area(name="Operacoes")
    project = repository.create_project(area_id=area.id, name="Processos")

    manual = repository.create_manual(project_id=project.id, content="# Draft")
    assert manual.project_id == project.id
    assert manual.content == "# Draft"

    updated = repository.update_manual(manual_id=manual.id, content="# Final\n\nDetalhes.")
    assert updated.id == manual.id
    assert updated.content.startswith("# Final")

    fetched = repository.get_manual(manual_id=manual.id)
    assert fetched is not None
    assert fetched.id == manual.id
    assert fetched.content == updated.content


def test_get_or_create_manual_creates_when_missing():
    area = repository.create_area(name="Operacoes")
    project = repository.create_project(area_id=area.id, name="Processos")

    manual = repository.get_or_create_manual(project_id=project.id)
    assert manual.project_id == project.id
    assert manual.content == ""

    manual_again = repository.get_or_create_manual(project_id=project.id)
    assert manual_again.id == manual.id


def test_manual_model_has_timestamp_columns():
    manual_table = Manual.__table__
    assert "created_at" in manual_table.columns
    assert "updated_at" in manual_table.columns
