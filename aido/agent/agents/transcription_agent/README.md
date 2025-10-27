# Transcription Agent

Este é um sub-agente especializado, usado como uma ferramenta (`agent-as-a-tool`) pelo `aido_orchestrator`.

## Responsabilidade

- Orquestrar o processo de transcrição de arquivos de áudio e vídeo, utilizando o serviço `Sussu`.

## Ferramentas (Tools)

As ferramentas deste agente são focadas na interação com o serviço de transcrição e no gerenciamento de arquivos:

- `sussu_client.py`: Cliente para se comunicar com a API do Sussu (iniciar transcrição, verificar status).
- `file_handler.py`: Ferramentas para gerenciar os arquivos de mídia de entrada e os textos de saída.
