"""Agente especializado em transcrição."""
from google.adk.agents import LlmAgent
from google.adk.tools import FunctionTool
from .tools import transcribe_with_sussu

def create_transcription_agent() -> LlmAgent:
    return LlmAgent(
        name="transcription_agent",
        model="gemini-1.5-flash-001",
        description="Especialista em transcrever arquivos de áudio e vídeo.",
        instruction="Sua única tarefa é receber o caminho de um arquivo e usar a ferramenta `transcribe_with_sussu` para transcrevê-lo.",
        tools=[FunctionTool(transcribe_with_sussu)],
    )