# Sprint 1 — UI, Organização de Projetos e Upload

O objetivo deste sprint é construir a interface principal, a lógica para organizar o trabalho em "Projetos" e "Áreas", e implementar o upload de arquivos.

---

## 1. Backlog da Tarefa 📋

| ID     | Tarefa Principal                                      | Dificuldade | Projeto de Referência |
| :----- | :---------------------------------------------------- | :---------- | :--- |
| T1-01  | Implementar Layout de 3 Colunas na UI                 | Média       | `adk_training/31_react_vite_adk_integration` |
| T1-02  | Implementar Lógica de Gerenciamento de Projetos (Backend) | Média       | - |
| T1-03  | Implementar Lógica de Gerenciamento de Áreas (Backend)  | Média       | - |
| T1-04  | Implementar Funcionalidade de Upload de Arquivos      | Alta        | `adk_training/19_artifacts` |

---

## 2. Detalhamento das Sub-Tarefas 🔎

### T1-01: Implementar Layout de 3 Colunas na UI (Dificuldade: Média)
- **Sub-tarefa 1.1**: No Next.js, usar CSS Grid ou Flexbox para criar o contêiner principal da aplicação.
- **Sub-tarefa 1.2**: Desenvolver os componentes básicos: `UploadPanel` (esquerda), `ChatPanel` (centro), e `ProjectsPanel` (direita).
- **Sub-tarefa 1.3**: Posicionar os componentes nas áreas designadas do layout.
- **Sub-tarefa 1.4**: Aplicar estilos iniciais para delinear visualmente cada painel.

### T1-02: Implementar Lógica de Gerenciamento de Projetos (Dificuldade: Média)
- **Sub-tarefa 2.1 (Backend)**: Em `agent.py`, criar o endpoint FastAPI `GET /projects`.
- **Sub-tarefa 2.2 (Backend)**: Criar o endpoint `POST /projects` que recebe um nome e cria um novo projeto no banco.
- **Sub-tarefa 2.3 (Frontend)**: Criar um serviço de API (`projectApi.ts`) com funções `fetchProjects()` e `createProject(name)`.
- **Sub-tarefa 2.4 (Frontend)**: No `ProjectsPanel`, usar `useEffect` para buscar e exibir a lista de projetos.
- **Sub-tarefa 2.5 (Frontend)**: Adicionar um botão "Novo Projeto" que chama a função `createProject()`.

### T1-03: Implementar Lógica de Gerenciamento de Áreas (Dificuldade: Média)
- **Sub-tarefa 3.1 (Backend)**: No `database.py`, criar o modelo `Area(Base)` e adicionar a `ForeignKey` na tabela `projects`.
- **Sub-tarefa 3.2 (Backend)**: Gerar uma nova migração com Alembic para aplicar a mudança no banco.
- **Sub-tarefa 3.3 (Backend)**: Criar o endpoint `GET /areas` para listar todas as áreas de negócio.
- **Sub-tarefa 3.4 (Backend)**: Criar o endpoint `GET /areas/{id}/projects` para listar projetos de uma área específica.

### T1-04: Implementar Funcionalidade de Upload de Arquivos (Dificuldade: Alta)
- **Sub-tarefa 4.1 (Frontend)**: No `UploadPanel`, usar `react-dropzone` ou similar para a UI de upload.
- **Sub-tarefa 4.2 (Frontend)**: Ao selecionar um arquivo, criar um `FormData` e enviá-lo via `fetch` para o endpoint `POST /upload`.
- **Sub-tarefa 4.3 (Backend)**: Criar o endpoint `POST /upload` que recebe o `UploadFile` do FastAPI.
- **Sub-tarefa 4.4 (Backend)**: Criar uma subpasta com o ID do projeto para organizar os arquivos salvos.
- **Sub-tarefa 4.5 (Backend)**: Salvar o arquivo em disco de forma segura (streaming).
- **Sub-tarefa 4.6 (Backend)**: Persistir o caminho do arquivo no banco de dados, associado ao projeto.

---

## 3. Checklist de Entrega 📦

- [ ] O layout de 3 colunas está implementado.
- [ ] O painel direito exibe a lista de projetos do banco de dados.
- [ ] O usuário consegue criar um novo projeto.
- [ ] O usuário consegue fazer upload de um arquivo, e o backend o salva corretamente.
- [ ] As APIs para listar Áreas e projetos por Área estão funcionando.
