# Sprint 4 — Persistência Final, Testes e Deploy

Este sprint final do MVP foca em consolidar o trabalho com a funcionalidade de "Salvar Conversa", realizar testes de ponta a ponta (E2E) e preparar a aplicação para o deploy.

---

## 1. Backlog da Tarefa 📋

| ID     | Tarefa Principal                                      | Dificuldade | Projeto de Referência |
| :----- | :---------------------------------------------------- | :---------- | :--- |
| T4-01  | Implementar Fluxo de Salvar e Restaurar Estado        | Alta        | `adk_training/08_state_memory` |
| T4-02  | Desenvolver e Executar Testes de Ponta a Ponta (E2E)    | Alta        | - |
| T4-03  | Preparar Artefatos de Deploy Simplificados            | Média       | `adk_training/23_production_deployment` |

---

## 2. Detalhamento das Sub-Tarefas 🔎

### T4-01: Implementar Fluxo de Salvar e Restaurar Estado (Dificuldade: Alta)
- **Sub-tarefa 1.1 (Frontend)**: No clique do botão "Salvar Conversa", coletar todo o estado relevante do projeto (histórico do chat, conteúdo do manual) em um objeto JSON.
- **Sub-tarefa 1.2 (Frontend)**: Enviar este objeto JSON via `POST` para um novo endpoint `/projects/{id}/save`.
- **Sub-tarefa 1.3 (Backend)**: Criar o endpoint `POST /projects/{id}/save` que valida o JSON recebido com um modelo Pydantic.
- **Sub-tarefa 1.4 (Backend)**: Implementar a lógica para persistir o estado no PostgreSQL dentro de uma transação atômica (ex: salvar o histórico em uma coluna `JSONB`).
- **Sub-tarefa 1.5 (Frontend)**: Ao carregar um projeto, chamar `GET /projects/{id}` para buscar o estado completo e usá-lo para "hidratar" a UI, restaurando o chat e o manual.

### T4-02: Desenvolver e Executar Testes de Ponta a Ponta (E2E) (Dificuldade: Alta)
- **Sub-tarefa 2.1**: Configurar um framework de E2E como Playwright ou Cypress.
- **Sub-tarefa 2.2**: Escrever um script de teste que simule o fluxo completo: criar projeto, fazer upload, confirmar transcrição, editar manual, salvar e recarregar para verificar a persistência.
- **Sub-tarefa 2.3**: Integrar a execução dos testes em um script de CI/CD.

### T4-03: Preparar Artefatos de Deploy Simplificados (Dificuldade: Média)
- **Sub-tarefa 3.1 (Simplificação)**: Atualizar o `docker-compose.yml` para refletir a nova arquitetura. Agora haverá apenas um serviço para o agente (`aido_orchestrator`), em vez de múltiplos.
- **Sub-tarefa 3.2 (Simplificação)**: Revisar e simplificar o `Procfile` para ter apenas um processo `web` para o agente FastAPI.
- **Sub-tarefa 3.3 (Configuração)**: Revisar o arquivo `.env.example` para remover variáveis de ambiente relacionadas à comunicação A2A, que não são mais necessárias.
- **Sub-tarefa 3.4 (Documentação)**: Atualizar a documentação de deploy para explicar que apenas um contêiner de agente precisa ser implantado, simplificando o processo no Cloud Run ou GKE.

---

## 3. Checklist de Entrega 📦

- [ ] O estado completo de um projeto (chat, manual) pode ser salvo e restaurado.
- [ ] Um roteiro de teste E2E valida o fluxo principal da aplicação.
- [ ] Os artefatos de deploy (`docker-compose.yml`, `Procfile`) estão atualizados e simplificados para a arquitetura `agent-as-a-tool`.