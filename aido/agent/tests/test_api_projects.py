from pathlib import Path

import repository
from tools import media_tools


def test_list_areas_returns_seeded_default(api_client):
    area = repository.get_default_area()

    response = api_client.get("/areas")
    assert response.status_code == 200
    payload = response.json()

    assert len(payload) == 1
    assert payload[0]["id"] == area.id
    assert payload[0]["name"] == area.name


def test_create_project_uses_default_area(api_client):
    area = repository.get_default_area()

    response = api_client.post("/projects", json={"name": "Novo Projeto"})
    assert response.status_code == 201
    project = response.json()

    assert project["name"] == "Novo Projeto"
    assert project["area_id"] == area.id
    assert "created_at" in project


def test_list_projects_and_filter_by_area(api_client):
    default_area = repository.get_default_area()
    other_area = repository.create_area(name="Financeiro")

    repository.create_project(area_id=default_area.id, name="Projeto A")
    repository.create_project(area_id=other_area.id, name="Projeto B")

    all_projects = api_client.get("/projects").json()
    assert {item["name"] for item in all_projects} == {"Projeto A", "Projeto B"}

    filtered = api_client.get(f"/areas/{other_area.id}/projects").json()
    assert [item["name"] for item in filtered] == ["Projeto B"]


def test_upload_asset_and_list(api_client, tmp_path, monkeypatch):
    area = repository.get_default_area()
    project = repository.create_project(area_id=area.id, name="Projeto Uploads")
    sample_analysis = {
        "status": "success",
        "duration_seconds": 120,
        "video_codec": "h264",
        "audio_codec": "aac",
        "estimated_transcription_minutes": 2.0,
    }
    monkeypatch.setattr(media_tools, "analyze_file", lambda path: sample_analysis)

    response = api_client.post(
        f"/projects/{project.id}/assets",
        files={"file": ("video.mp4", b"conteudo fake", "video/mp4")},
    )
    assert response.status_code == 201

    asset = response.json()
    assert asset["original_name"] == "video.mp4"
    assert asset["project_id"] == project.id
    assert asset["pipeline_command"]["action"] == "request_confirmation"
    assert asset["pipeline_command"]["data"]["analysis"] == sample_analysis
    assert Path(asset["stored_path"]).exists()
    assert Path(asset["stored_path"]).is_file()

    listing = api_client.get(f"/projects/{project.id}/assets").json()
    assert len(listing) == 1
    assert listing[0]["id"] == asset["id"]


def test_confirm_without_pending_asset_returns_error(api_client):
    response = api_client.post("/pipeline/confirm")
    assert response.status_code == 400


def test_confirm_transcription_success(api_client, tmp_path, monkeypatch):
    area = repository.get_default_area()
    project = repository.create_project(area_id=area.id, name="Pipeline")

    sample_analysis = {
        "status": "success",
        "duration_seconds": 100,
        "estimated_transcription_minutes": 2.0,
    }
    monkeypatch.setattr(media_tools, "analyze_file", lambda path: sample_analysis)

    api_client.post(
        f"/projects/{project.id}/assets",
        files={"file": ("video.mp4", b"fake", "video/mp4")},
    )

    monkeypatch.setattr(
        media_tools,
        "transcribe_with_sussu",
        lambda path: {"status": "success", "transcription_text": "texto"},
    )

    response = api_client.post("/pipeline/confirm")
    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "transcribed"
    assert payload["transcription_text"] == "texto"

def test_get_and_update_manual(api_client):
    area = repository.get_default_area()
    project = repository.create_project(area_id=area.id, name="Manual Project")

    response = api_client.get(f"/projects/{project.id}/manual")
    assert response.status_code == 200
    manual = response.json()
    assert manual["content"] == ""

    update_response = api_client.post(
        f"/projects/{project.id}/manual",
        json={"content": "# Manual"},
    )
    assert update_response.status_code == 200
    updated = update_response.json()
    assert updated["content"] == "# Manual"

    download = api_client.get(f"/manuals/{updated['id']}/download?format=markdown")
    assert download.status_code == 200
    assert download.text == "# Manual"
