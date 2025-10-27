from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Optional

from tools import media_tools


@dataclass
class VideoProcessingState:
    pending_asset_path: Optional[str] = None
    pending_asset_name: Optional[str] = None
    pending_project_id: Optional[int] = None
    current_project_id: Optional[int] = None
    transcription_text: Optional[str] = None
    manual_content: Optional[str] = None
    analysis: Optional[Dict[str, Any]] = None
    status: str = "idle"
    progress: float = 0.0
    last_error: Optional[str] = None


class PipelineController:
    def __init__(self) -> None:
        self.state = VideoProcessingState()

    def handle_local_asset(
        self,
        file_path: str,
        original_name: str,
        *,
        project_id: Optional[int] = None,
    ) -> Dict[str, Any]:
        analysis = media_tools.analyze_file(file_path)
        self.state.pending_asset_path = file_path
        self.state.pending_asset_name = original_name
        self.state.pending_project_id = project_id
        if project_id is not None:
            self.state.current_project_id = project_id
        self.state.analysis = analysis
        self.state.status = "awaiting_confirmation"
        self.state.progress = 0.1
        return {
            "action": "request_confirmation",
            "data": {
                "file_name": original_name,
                "analysis": analysis,
            },
        }

    def confirm_transcription(self) -> Dict[str, Any]:
        if not self.state.pending_asset_path:
            raise RuntimeError("Nenhum arquivo pendente para transcricao.")

        result = media_tools.transcribe_with_sussu(self.state.pending_asset_path)
        self.state.transcription_text = result.get("transcription_text")
        self.state.status = "transcribed"
        self.state.progress = 0.6
        self.state.pending_asset_path = None
        self.state.pending_asset_name = None
        self.state.pending_project_id = None
        self.state.last_error = None
        return {
            "status": "transcribed",
            "transcription_text": self.state.transcription_text,
            "output_dir": result.get("output_dir"),
        }



