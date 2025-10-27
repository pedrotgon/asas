# Arquitetura da Aplicação AIDO (12-Factor)

Este documento descreve a arquitetura do AIDO, projetada seguindo os princípios da metodologia [The Twelve-Factor App](https://12factor.net/pt_br/). O objetivo é criar uma aplicação robusta, escalável e de fácil manutenção, ideal para um deploy contínuo.

---

## 1. Visão Geral dos Componentes

A aplicação é composta por dois processos principais que se comunicam via API:

```mermaid
graph TD
    Usuario --> B["🖥️ Frontend (Next.js)"];
    B -- "Solicitações API (AG-UI)" --> A["🧠 Backend (Python/ADK)"];
    A -- "Respostas e Comandos para UI" --> B;
    A -- "Interage com" --> DB[PostgreSQL];
```

-   **Frontend (`web`)**: Uma aplicação Next.js responsável por toda a interface e experiência do usuário. Ele se comunica com o backend usando o protocolo AG-UI.
-   **Backend (`agent`)**: Um servidor Python (FastAPI) que executa o agente AIDO, construído com o Google ADK. Ele contém toda a lógica de negócios, orquestração e comunicação com serviços de apoio.
-   **Banco de Dados (`database`)**: Uma instância PostgreSQL, tratada como um recurso acoplado, que armazena todo o estado da aplicação (projetos, manuais, etc.).

---

## 2. Análise de Aderência aos 12 Fatores

A seguir, uma análise detalhada da nossa arquitetura em relação a cada um dos 12 fatores.

| Fator | Status | Análise e Implementação no AIDO |
| :--- | :--- | :--- |
| **I. Base de Código** | ✅ Aderente | O projeto existe como uma única base de código no Git, servindo a múltiplos deploys (dev, staging, prod), o que garante consistência. |
| **II. Dependências** | ✅ Aderente | As dependências são explicitamente declaradas e isoladas via `package.json` (frontend) e `requirements.txt` (backend). |
| **III. Configurações** | ✅ Aderente | Todas as configurações que variam entre ambientes (chaves de API, `DATABASE_URL`) são injetadas através de variáveis de ambiente. Nenhum dado sensível é escrito no código. |
| **IV. Serviços de Apoio** | ✅ Aderente | O PostgreSQL é tratado como um serviço de apoio anexado. A aplicação se conecta a ele através de uma URL fornecida na variável de ambiente `DATABASE_URL`, sem distinção entre um banco local ou um serviço na nuvem. |
| **V. Build, Release, Run** | ✅ Aderente | As fases são estritamente separadas. **Build**: instala dependências e compila o Next.js. **Release**: (Futuro) empacota o build em uma imagem Docker. **Run**: executa os processos da aplicação. |
| **VI. Processos** | ✅ Aderente | A aplicação é executada como dois processos sem estado (stateless): `web` e `agent`. Todo o estado que precisa persistir é armazenado no banco de dados (serviço de apoio). |
| **VII. Vínculo de Porta** | ✅ Aderente | Cada processo (frontend e backend) é autossuficiente e expõe seu serviço em uma porta de rede, que é injetada pelo ambiente de execução. |
| **VIII. Concorrência** | ✅ Aderente | O modelo de processos `web` e `agent` permite escalar horizontalmente. Podemos adicionar mais instâncias de cada processo de forma independente para lidar com o aumento da carga. |
| **IX. Descartabilidade** | ✅ Aderente | Os processos são descartáveis, permitindo inícios e paradas rápidas. Isso torna a aplicação robusta, facilitando deploys, recuperação de falhas e escalonamento. O uso de contêineres (Docker) reforça esse fator. |
| **X. Paridade Dev/Prod** | ✅ Aderente | Mantemos os ambientes de desenvolvimento e produção o mais similares possível, utilizando as mesmas tecnologias (Node, Python, Postgres) e o mesmo mecanismo de configuração (variáveis de ambiente), preferencialmente com Docker Compose em dev. |
| **XI. Logs** | ✅ Aderente | Os processos `web` e `agent` escrevem seus logs (eventos não-bufferizados) na saída padrão (`stdout`), tratando-os como um fluxo. A responsabilidade de coletar e gerenciar esses logs é do ambiente de execução. |
| **XII. Processos de Admin** | ✅ Aderente | Tarefas administrativas, como migrações de banco de dados (ex: usando `alembic`), são executadas como processos pontuais (one-off), separados dos processos principais da aplicação. |