"""Agente especializado em escrever manuais."""
from google.adk.agents import LlmAgent
from google.adk.tools import FunctionTool
from .tools import format_text_as_manual

def create_manual_writer_agent() -> LlmAgent:
    return LlmAgent(
        name="manual_writer_agent",
        model="gemini-1.5-flash-001",
        description="Especialista em transformar textos brutos em manuais técnicos bem estruturados.",
        instruction="Sua única tarefa é receber um texto (transcrição) e usar a ferramenta `format_text_as_manual` para estruturá-lo como um manual.",
        tools=[FunctionTool(format_text_as_manual)],
    )