# Referências de Tutoriais do Google ADK para o Projeto AIDO

## 1. Propósito

Este diretório contém uma seleção curada de tutoriais e padrões de arquitetura extraídos da documentação oficial do Google Agent Development Kit (ADK). As referências aqui foram escolhidas especificamente por sua relevância direta aos desafios de arquitetura e implementação do nosso projeto **AIDO**.

O objetivo é criar uma base de conhecimento focada, permitindo consultas rápidas aos padrões que usaremos em cada sprint, sem a necessidade de navegar por toda a documentação do ADK.

---

## 2. Estrutura e Relevância dos Tópicos

Cada subpasta corresponde a um tutorial ou conceito chave que será aplicado no desenvolvimento do AIDO.

-   ### `04_sequential_workflows`
    -   **Conteúdo:** Padrão de execução de agentes em uma ordem estrita.
    -   **Relevância para o AIDO:** Essencial para o nosso pipeline de processamento de mídia, onde o `transcription_agent` deve rodar antes do `manual_writer_agent`.

-   ### `07_loop_agents`
    -   **Conteúdo:** Padrão de execução iterativa de um ou mais agentes até que uma condição seja satisfeita.
    -   **Relevância para o AIDO:** Fundamental para o `manual_writer_agent`, que usará um loop de "crítica e refinamento" para melhorar a qualidade do manual gerado a cada iteração.

-   ### `08_state_memory`
    -   **Conteúdo:** Padrões para gerenciamento de estado da sessão e persistência de dados.
    -   **Relevância para o AIDO:** Base para o **Sprint 2**, onde implementaremos a conexão com o banco de dados PostgreSQL para dar memória de longo prazo ao nosso sistema.

-   ### `17_agent_to_agent`
    -   **Conteúdo:** Padrões para comunicação entre agentes distintos, potencialmente em serviços separados.
    -   **Relevância para o AIDO:** Alinhado com a arquitetura do projeto de referência do "AI Agent Bakeoff", nos prepara para futuras expansões onde agentes podem operar como microserviços.

-   ### `23_production_deployment`
    -   **Conteúdo:** Guias e melhores práticas para fazer o deploy de aplicações ADK em produção.
    -   **Relevância para o AIDO:** Material de referência direto para o **Sprint 4**, que foca em containerizar nossa aplicação com Docker e fazer o deploy no Google Cloud Run.

-   ### `29_ui_integration_intro` e `31_react_vite_adk_integration`
    -   **Conteúdo:** Introdução à integração com UIs e um guia específico para conectar o ADK com um frontend React + Vite.
    -   **Relevância para o AIDO:** É o nosso guia principal para o **Sprint 3**, detalhando como usar o `CopilotKit/AG-UI` para construir nossa interface de usuário interativa.

---

## 3. Como Usar

Cada pasta deve conter o arquivo `.md` do tutorial correspondente, copiado da fonte original (`E:\AI\asas\asas\training\adk_training\docs\docs`). Isso nos dá um acesso rápido e focado aos exemplos de código e explicações mais importantes para o nosso projeto.
