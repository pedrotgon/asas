import pytest

from agents.aido_orchestrator.controller import PipelineController
from tools import media_tools


def test_handle_local_asset_requests_confirmation(monkeypatch, tmp_path):
    controller = PipelineController()
    asset_path = tmp_path / "video.mp4"
    asset_path.write_bytes(b"dados")

    sample_analysis = {
        "status": "success",
        "duration_seconds": 120.0,
        "video_codec": "h264",
        "audio_codec": "aac",
        "estimated_transcription_minutes": 2.4,
    }

    monkeypatch.setattr(media_tools, "analyze_file", lambda path: sample_analysis)

    payload = controller.handle_local_asset(str(asset_path), "video.mp4", project_id=123)

    assert payload["action"] == "request_confirmation"
    assert payload["data"]["analysis"] == sample_analysis
    assert controller.state.status == "awaiting_confirmation"
    assert controller.state.pending_asset_path == str(asset_path)
    assert controller.state.pending_project_id == 123
    assert controller.state.current_project_id == 123


def test_confirm_transcription_runs_pipeline(monkeypatch, tmp_path):
    controller = PipelineController()
    asset_path = tmp_path / "video.mp4"
    asset_path.write_bytes(b"dados")

    controller.state.pending_asset_path = str(asset_path)
    controller.state.pending_asset_name = "video.mp4"
    controller.state.pending_project_id = 5
    controller.state.current_project_id = 5
    controller.state.status = "awaiting_confirmation"

    transcription_result = {
        "status": "success",
        "transcription_text": "texto transcrito",
        "output_dir": str(tmp_path / "out"),
    }

    monkeypatch.setattr(media_tools, "transcribe_with_sussu", lambda path: transcription_result)

    response = controller.confirm_transcription()

    assert response["status"] == "transcribed"
    assert controller.state.transcription_text == "texto transcrito"
    assert controller.state.status == "transcribed"
    assert controller.state.pending_asset_path is None


def test_confirm_without_pending_asset():
    controller = PipelineController()
    with pytest.raises(RuntimeError):
        controller.confirm_transcription()

