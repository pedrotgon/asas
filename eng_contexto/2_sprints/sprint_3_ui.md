# Sprint 3 — UI, Geração e Edição do Manual

O objetivo deste sprint é pegar o texto transcrito, gerar um manual estruturado, e implementar a UI para o seletor de Áreas e para a edição do manual.

---

## 1. Backlog da Tarefa 📋

| ID     | Tarefa Principal                                      | Dificuldade | Projeto de Referência |
| :----- | :---------------------------------------------------- | :---------- | :--- |
| T3-01  | Implementar Ferramenta de Geração de Manual (Backend) | Média       | - |
| T3-02  | Implementar Seletor de Áreas (Frontend)               | Média       | `adk_training/31_react_vite_adk_integration` |
| T3-03  | Implementar Editor de Manual (Frontend)               | Alta        | `adk_training/31_react_vite_adk_integration` |
| T3-04  | Implementar Ações de Salvar e Download (Backend & UI) | Média       | - |

---

## 2. Detalhamento das Sub-Tarefas 🔎

### T3-01: Implementar Ferramenta de Geração de Manual (Dificuldade: Média)
- **Sub-tarefa 1.1**: Criar o módulo `aido/agent/tools/document_tools.py`.
- **Sub-tarefa 1.2**: Implementar a ferramenta `generate_manual(transcription: str)`.
- **Sub-tarefa 1.3**: Desenvolver um prompt de sistema detalhado que instrua o LLM a converter o texto bruto em um manual bem-estruturado (Markdown).
- **Sub-tarefa 1.4**: No `aido_orchestrator`, chamar a ferramenta `generate_manual` automaticamente após uma transcrição bem-sucedida.

### T3-02: Implementar Seletor de Áreas (Dificuldade: Média)
- **Sub-tarefa 2.1**: Criar um serviço de API no frontend (`areaApi.ts`) para chamar o endpoint `GET /areas`.
- **Sub-tarefa 2.2**: No `ProjectsPanel.tsx`, buscar a lista de áreas na montagem do componente.
- **Sub-tarefa 2.3**: Renderizar um componente `<select>` no topo do painel com as áreas buscadas.
- **Sub-tarefa 2.4**: Manter a "área selecionada" em um estado do React.
- **Sub-tarefa 2.5**: Ao trocar a área, disparar uma nova chamada de API para `GET /areas/{area_id}/projects` e atualizar a lista de projetos exibida.

### T3-03: Implementar Editor de Manual (Dificuldade: Alta)
- **Sub-tarefa 3.1**: Adicionar uma biblioteca de edição de texto rico (ex: `react-quill`) ao `package.json`.
- **Sub-tarefa 3.2**: Criar um componente `ManualEditor.tsx` que renderiza o editor.
- **Sub-tarefa 3.3**: Configurar o editor para receber o conteúdo do manual (`value`) e uma função `onChange` como props.
- **Sub-tarefa 3.4**: Integrar o `ManualEditor` na interface principal, para que seja exibido quando um manual for gerado.

### T3-04: Implementar Ações de Salvar e Download (Dificuldade: Média)
- **Sub-tarefa 4.1 (Backend)**: Criar os endpoints `POST /manuals/{id}` (para salvar) e `GET /manuals/{id}/download` (para baixar).
- **Sub-tarefa 4.2 (Frontend)**: Adicionar um botão "Salvar Manual" que envia o conteúdo atual do editor para o backend.
- **Sub-tarefa 4.3 (Backend)**: Implementar a lógica de salvamento que atualiza o conteúdo do manual no banco de dados.
- **Sub-tarefa 4.4 (Frontend)**: Adicionar um botão "Download" que faz a requisição ao backend, especificando o formato (PDF/Markdown).
- **Sub-tarefa 4.5 (Backend)**: Implementar a lógica de download, que converte o conteúdo para PDF se necessário (usando `pypandoc` ou similar) antes de retornar o arquivo.

---

## 3. Checklist de Entrega 📦

- [ ] O agente gera um manual estruturado a partir de uma transcrição.
- [ ] A UI exibe um seletor de Áreas que filtra a lista de projetos.
- [ ] A UI exibe o manual gerado em um editor de texto rico.
- [ ] O usuário consegue editar, salvar e baixar o manual.
