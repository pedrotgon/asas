# Manual Writer Agent

Este é um sub-agente especializado, usado como uma ferramenta (`agent-as-a-tool`) pelo `aido_orchestrator`.

## Responsabilidade

- Receber um texto (geralmente uma transcrição) e transformá-lo em um manual técnico bem estruturado, seguindo um formato predefinido.

## Ferramentas (Tools)

As ferramentas deste agente são focadas em processamento e estruturação de texto:

- `text_formatter.py`: Ferramentas para limpar, formatar e dividir o texto de entrada.
- `template_loader.py`: Ferramentas para carregar e aplicar templates de manuais.
