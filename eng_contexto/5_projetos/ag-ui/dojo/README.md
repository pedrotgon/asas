# AG-UI Dojo - Padrões de Referência para o Projeto AIDO

## 1. Propósito

Este diretório contém uma seleção curada de exemplos práticos do **AG-UI Dojo**, que servem como a principal fonte de referência para a integração entre nosso backend **Google ADK** e o frontend **React/CopilotKit**.

Cada subpasta demonstra um padrão de arquitetura específico e fundamental para a construção das funcionalidades interativas do AIDO.

---

## 2. Índice de Padrões

Abaixo está um resumo de cada padrão de referência contido neste Dojo.

### 🤖 `agentic_chat`
-   **Padrão:** Ferramentas de Frontend.
-   **Descrição:** Demonstra o conceito fundamental de como um agente de backend (Python) pode chamar uma função no frontend (React) para manipular diretamente a interface do usuário.
-   **Relevância:** Base para qualquer interação onde o agente precisa afetar a UI.

### 🖼️ `backend_tool_rendering`
-   **Padrão:** Renderização Customizada de Ferramentas de Backend.
-   **Descrição:** Mostra como o frontend pode prover uma interface customizada (um "card" de clima) para exibir os resultados de uma ferramenta que foi executada no backend.
-   **Relevância:** Útil para exibir resultados de buscas ou dados complexos de forma rica.

### ✋ `human_in_the_loop`
-   **Padrão:** Aprovação de Usuário (Human-in-the-Loop).
-   **Descrição:** Implementa um fluxo onde o agente pausa sua execução, apresenta um plano para o usuário, e só continua após receber a aprovação (ou modificação) explícita do usuário.
-   **Relevância:** Essencial para o nosso **HITL 1 (Aprovação de Transcrição)**.

### 🔄 `shared_state`
-   **Padrão:** Sincronização de Estado Bidirecional.
-   **Descrição:** Demonstra como a UI e o agente podem ler e escrever na mesma estrutura de dados em tempo real, permitindo uma colaboração fluida.
-   **Relevância:** Essencial para o nosso **HITL 2 (Editor de Manual Interativo)**.

### 🎨 `tool_based_generative_ui`
-   **Padrão:** UI Gerada por Ferramenta.
-   **Descrição:** Mostra como um agente pode gerar o conteúdo estruturado para um componente de UI complexo, que o frontend então renderiza.
-   **Relevância:** Abre portas para o agente criar visualizações de dados, tabelas ou outros elementos de UI dinamicamente.
