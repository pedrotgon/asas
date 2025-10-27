import json
from pathlib import Path
from subprocess import CompletedProcess

import pytest

from tools import media_tools


def test_analyze_file_parses_metadata(monkeypatch):
    sample = {
        "format": {"duration": "120.0", "bit_rate": "800000"},
        "streams": [
            {"codec_type": "video", "codec_name": "h264"},
            {"codec_type": "audio", "codec_name": "aac"},
        ],
    }

    def fake_run(cmd, capture_output, text, check):
        return CompletedProcess(cmd, 0, stdout=json.dumps(sample), stderr="")

    monkeypatch.setattr(media_tools.subprocess, "run", fake_run)

    result = media_tools.analyze_file("video.mp4")
    assert result["duration_seconds"] == 120.0
    assert result["video_codec"] == "h264"
    assert result["audio_codec"] == "aac"
    assert result["estimated_transcription_minutes"] == pytest.approx(2.4)


def test_analyze_file_errors_on_failure(monkeypatch):
    def fake_run(cmd, capture_output, text, check):
        return CompletedProcess(cmd, 1, stdout="", stderr="boom")

    monkeypatch.setattr(media_tools.subprocess, "run", fake_run)

    with pytest.raises(RuntimeError):
        media_tools.analyze_file("video.mp4")


def test_transcribe_with_sussu_reads_generated_text(tmp_path, monkeypatch):
    output_dir = tmp_path / "sussu"
    output_dir.mkdir()

    def fake_mkdtemp(dir=None):
        return str(output_dir)

    def fake_run(cmd, capture_output, text, check):
        transcript_path = output_dir / "video.txt"
        transcript_path.write_text("conteudo transcrito")
        return CompletedProcess(cmd, 0, stdout="done", stderr="")

    monkeypatch.setattr(media_tools.tempfile, "mkdtemp", fake_mkdtemp)
    monkeypatch.setattr(media_tools.subprocess, "run", fake_run)

    source_path = tmp_path / "video.mp4"
    source_path.write_bytes(b"dados")
    result = media_tools.transcribe_with_sussu(source_path)
    assert result["status"] == "success"
    assert result["transcription_text"] == "conteudo transcrito"
    assert Path(result["source_path"]).name == "video.mp4"

