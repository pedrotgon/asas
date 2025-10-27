# MVP – AIDO 12-Factor (Distribuição Google Cloud)

## 1. Objetivo
- Entregar um produto mínimo viável que converta vídeos em manuais editáveis com experiência guiada via AG-UI.
- Garantir aderência integral aos 12 fatores, permitindo deploy escalável no Google Cloud (última sprint).
- Dar controle total ao usuário sobre estado, persistência e execuções determinísticas.

## 2. Escopo Funcional
1. **Dashboard PARA (Áreas e Projetos)**
   - Painel lateral direito com:
     - No topo, um seletor de **Área (BU)**, permitindo que usuários com múltiplas permissões (ex: gerentes) alternem o contexto.
     - Abaixo, a lista de **Projetos** (chats) filtrada de acordo com a Área selecionada.
   - Cada projeto agrega conversas, manuais, vídeos, uploads (arquivos do usuário).
2. **Chat central + Painel de Arquivos**
   - Centro: chat AG-UI com fluxo `agentic_chat` + `shared_state`.
   - Lateral esquerda: zona de upload (vídeos, PPT, PDF, áudio). Estado sincronizado com backend.
3. **Controle de Conversas**
   - Botão “Salvar conversa” no canto superior direito.
   - Conversa só persiste no Postgres quando usuário clicar (HITL, padrão `human_in_the_loop`).
4. **Transcrição com Sussu**
   - Upload ou apontar áudio/vídeo → agente gera mini relatório com estimativa (using `tool_based_generative_ui`).
   - Usuário confirma/nega via UI (HITL 1). Após confirmação, sequential agent dispara pipeline Sussu.
5. **Manual Gerado + Edição**
   - Conteúdo exibido em card editável (Markdown). Edição via `shared_state`.
   - Ações: baixar (PDF/Markdown) e salvar no projeto (botões usando `backend_tool_rendering`).
6. **Root Agent e Orquestração**
   - Root agent (AG-UI) coordena os sub-agentes (transcrição e manual writer) como ferramentas internas (agent-as-a-tool).
   - Usuário pode iniciar/pausar processos determinísticos; caso inativo, root assume defaults.

## 3. Arquitetura de MVP
| Camada | Descrição | 12-Factor |
| --- | --- | --- |
| Next.js + AG-UI | UI com chat central e painéis laterais (5 padrões do Dojo aplicados) | Config via `AGENT_BASE_URL`, assets estáticos |
| Root Agent (FastAPI + ADK) | Expõe endpoints AG-UI, gerencia estado e orquestra os sub-agentes (transcrição e escrita) como ferramentas internas ('agent-as-a-tool'). | `AIDO_*`, `GOOGLE_API_KEY`, `DATABASE_URL` |
| Postgres | Armazena projetos, conversas, manuais, metadados de arquivos | Serviço de apoio configurável |
| Object Storage (GCS) | Uploads do usuário, áudios temporários | Config via env (`STORAGE_BUCKET`) |

## 4. Fluxo de Usuário
1. Seleciona/Cria projeto → chat carrega contexto do projeto (padrão `shared_state`).
2. Faz upload de arquivo (painel esquerdo) → backend registra no projeto.
3. Solicita transcrição → root agent gera mini relatório (`tool_based_generative_ui`) + pede aprovação (`human_in_the_loop`).
4. Ao confirmar, sequential agent dispara Sussu → progresso exibido no chat (`backend_tool_rendering`).
5. Manual é gerado → usuário pode editar inline (estado sincronizado) e salvar/baixar.
6. Ao fim, usuário clica em “Salvar conversa”; root agent persiste histórico no Postgres.

## 5. Implementação 12-Factor (MVP)
- **Dependências**: `package-lock.json` e `agent/requirements.txt` com pins. Instalação via scripts.
- **Configurações**: `.env.example` terá `DATABASE_URL`, `STORAGE_BUCKET`, `SUSSU_ENDPOINT`, `ROOT_AGENT_URL`.
- **Serviços de Apoio**: Localmente Postgres + supabase/docker; produção → Cloud SQL + GCS.
- **Build/Release/Run**: Pipelines separados (CI). `Procfile` com `web`, `agent`, `worker`.
- **Processos**: Root agent (FastAPI), sequential worker (celery/async), Next.js (SSR).
- **Logs**: stdout/stderr com correlação de request.
- **Tarefas admin**: `alembic upgrade head`, `scripts/seed_projects.py`.

## 6. Backlog Técnico MVP
1. **Modelagem Postgres**
   - Tabelas: `projects`, `conversations`, `messages`, `assets`, `manuals`, `transcriptions`.
   - Migrations com Alembic.
2. **Integração AG-UI**
   - Aplicar padrões `agentic_chat`, `backend_tool_rendering`, `human_in_the_loop`, `shared_state`, `tool_based_generative_ui` em componentes Next.js.
3. **Root Agent**
   - State machine para controlar sequential agents e autorização usuário.
   - Endpoints REST/AG-UI para CRUD de projetos e conversas.
4. **Pipeline Sussu**
   - Adotar repo `luizomf/sussu` como submódulo ou serviço externo.
   - Wrapper Python para chamar Sussu (estimativa + transcrição).
5. **UI/UX**
   - Layout com painéis laterais, chat central, botões de ação. Uso de Tailwind + componentes AG-UI.
   - Estados de carregamento, erros, confirmação.
6. **Persistência Condicional**
   - Persistir conversa/manual somente quando usuário acionar botão “Salvar”.
   - Implementar versionamento manual (permitir histórico).
7. **Relatórios**
   - Mini relatório gerado antes da transcrição com estimativas e metadados do arquivo.
8. **Deploy MVP (pré Google Cloud)**
   - Docker Compose com Next.js + agent + Postgres + Redis (se necessário).
   - Scripts CI para build/test/lint.

## 7. Próximos Passos
1. Atualizar `.env.example` com novas variáveis (DB, storage, Sussu).
2. Criar migrations iniciais + modelos Pydantic/ORM.
3. Desenhar wireframes da UI (chat + barras laterais).
4. Implementar root agent com fluxo HITL completo.
5. Integrar Sussu em ambiente local e validar pipeline.
6. Preparar scripts Docker + documentação de deploy para Google Cloud (Cloud Run + Cloud SQL).
