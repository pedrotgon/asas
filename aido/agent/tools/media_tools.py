from __future__ import annotations

import json
import os
import subprocess
import tempfile
from pathlib import Path
from typing import Any, Dict

FFPROBE_BIN = os.getenv("FFPROBE_BIN", "ffprobe")
SUSSU_BIN = os.getenv("SUSSU_BIN", "sussu")
SUSSU_MODEL = os.getenv("SUSSU_MODEL", "medium")

UPLOAD_ROOT = Path(os.getenv("UPLOAD_ROOT", Path.cwd() / "uploads"))
TRANSCRIPTION_ROOT = Path(os.getenv("SUSSU_OUTPUT_ROOT", UPLOAD_ROOT / "transcriptions"))


def _run_command(command: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(command, capture_output=True, text=True, check=False)


def analyze_file(file_path: str | Path) -> Dict[str, Any]:
    """Executa o ffprobe para coletar metadados do arquivo."""
    command = [
        FFPROBE_BIN,
        "-v",
        "quiet",
        "-print_format",
        "json",
        "-show_format",
        "-show_streams",
        str(file_path),
    ]

    result = _run_command(command)
    if result.returncode != 0:
        raise RuntimeError(f"ffprobe failed: {result.stderr.strip()}")

    payload = json.loads(result.stdout or "{}")
    format_info = payload.get("format", {})
    streams = payload.get("streams", [])

    duration = float(format_info.get("duration") or 0.0)
    bit_rate = int(format_info.get("bit_rate") or 0)

    video_codec = next((s.get("codec_name") for s in streams if s.get("codec_type") == "video"), None)
    audio_codec = next((s.get("codec_name") for s in streams if s.get("codec_type") == "audio"), None)

    estimated_minutes = round((duration / 60.0) * 1.2, 2)

    return {
        "status": "success",
        "file_path": str(file_path),
        "duration_seconds": duration,
        "bit_rate": bit_rate,
        "video_codec": video_codec,
        "audio_codec": audio_codec,
        "estimated_transcription_minutes": estimated_minutes,
    }


def transcribe_with_sussu(file_path: str | Path) -> Dict[str, Any]:
    """Chama o Sussu/Whisper para transcrever o arquivo e retorna o texto gerado."""
    source = Path(file_path)
    if not source.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {source}")

    TRANSCRIPTION_ROOT.mkdir(parents=True, exist_ok=True)
    output_dir = Path(tempfile.mkdtemp(dir=TRANSCRIPTION_ROOT))

    command = [
        SUSSU_BIN,
        "transcribe",
        str(source),
        "--model",
        SUSSU_MODEL,
        "--output",
        str(output_dir),
    ]

    result = _run_command(command)
    if result.returncode != 0:
        raise RuntimeError(f"Sussu failed: {result.stderr.strip()}")

    transcript_files = sorted(output_dir.glob("*.txt"))
    if not transcript_files:
        raise RuntimeError("Transcription output not found")

    transcription_text = transcript_files[0].read_text(encoding="utf-8").strip()

    return {
        "status": "success",
        "source_path": str(source.resolve()),
        "output_dir": str(output_dir),
        "transcription_text": transcription_text,
    }
