# Sprint 2 — Fluxo de Transcrição Interativo

O objetivo deste sprint é implementar o fluxo de transcrição com intervenção humana (Human-in-the-Loop), desde a análise do arquivo até a execução da ferramenta de transcrição.

---

## 1. Backlog da Tarefa 📋

| ID     | Tarefa Principal                                      | Dificuldade | Projeto de Referência |
| :----- | :---------------------------------------------------- | :---------- | :--- |
| T2-01  | Implementar Ferramentas de Mídia (Análise e Transcrição) | Média       | - |
| T2-02  | Orquestrar o Fluxo "Human-in-the-Loop" (HITL)         | Alta        | `adk_training/30_ui_integration_intro` |

---

## 2. Detalhamento das Sub-Tarefas 🔎

### T2-01: Implementar Ferramentas de Mídia (Dificuldade: Média)
- **Sub-tarefa 1.1**: Criar o módulo `aido/agent/tools/media_tools.py`.
- **Sub-tarefa 1.2**: Implementar a ferramenta `analyze_file(file_path)`, que usa `ffprobe` via `subprocess` para extrair metadados do arquivo de mídia (duração, codec).
- **Sub-tarefa 1.3**: Na mesma ferramenta, adicionar uma lógica para estimar o tempo de transcrição com base na duração.
- **Sub-tarefa 1.4**: Implementar a ferramenta `transcribe_with_sussu(file_path)`, que monta e executa o comando do `whisper` via `subprocess`.
- **Sub-tarefa 1.5**: Na `transcribe_with_sussu`, adicionar a lógica para ler o arquivo `.txt` gerado pelo Whisper e retornar seu conteúdo.

### T2-02: Orquestrar o Fluxo "Human-in-the-Loop" (Dificuldade: Alta)
- **Sub-tarefa 2.1 (Backend)**: No `aido_orchestrator`, após o upload de um arquivo, chamar a ferramenta `analyze_file`.
- **Sub-tarefa 2.2 (Backend)**: Após a análise, fazer o agente retornar um "comando" estruturado para a UI (ex: `{ "action": "request_confirmation", "data": { ... } }`), solicitando a confirmação do usuário.
- **Sub-tarefa 2.3 (Frontend)**: Implementar a lógica na UI para interpretar o comando `request_confirmation`.
- **Sub-tarefa 2.4 (Frontend)**: Criar e renderizar um componente `ConfirmationCard.tsx` com os dados do relatório e os botões "Confirmar" e "Cancelar".
- **Sub-tarefa 2.5 (Frontend)**: Ao clicar em "Confirmar", enviar uma nova mensagem ao agente com uma resposta específica (ex: `transcription_confirmed`).
- **Sub-tarefa 2.6 (Backend)**: No `aido_orchestrator`, implementar a lógica que aguarda a mensagem `transcription_confirmed` para então chamar a ferramenta `transcribe_with_sussu`.

---

## 3. Checklist de Entrega 📦

- [ ] O agente consegue analisar um arquivo de vídeo e retornar seus metadados.
- [ ] A UI exibe um componente de confirmação para o usuário após o upload.
- [ ] O processo de transcrição só é iniciado após a confirmação explícita do usuário.
- [ ] O texto da transcrição é retornado com sucesso para o agente.