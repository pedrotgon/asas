# AIDO Orchestrator Agent

Este é o agente principal (root agent) da aplicação AIDO.

## Responsabilidades

1.  **Interface com o Usuário**: Gerencia toda a comunicação com o frontend através do protocolo AG-UI.
2.  **Orquestração de Sub-Agentes**: Coordena a execução dos agentes de transcrição e escrita, tratando-os como ferramentas internas (`agent-as-a-tool`).
3.  **Gerenciamento de Estado**: Controla o estado da sessão de chat e o fluxo de trabalho do usuário.

## Ferramentas (Tools)

O orquestrador utiliza dois tipos de ferramentas:

1.  **Ferramentas Próprias**: Funções para tarefas gerais, como buscas na web.
    - `google_search.py`

2.  **Agentes como Ferramentas**: Invoca os sub-agentes para realizar tarefas especializadas.
    - `transcription_agent_tool` (invoca o `transcription_agent`)
    - `manual_writer_agent_tool` (invoca o `manual_writer_agent`)
