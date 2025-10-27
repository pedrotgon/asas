# Digital Twin: A Arquitetura do Agente AIDO

Este documento é o raio-x do "Cérebro" do AIDO. Ele descreve a arquitetura do agente, que é baseada em um **orquestrador central (`Root Agent`)** que utiliza um conjunto de **ferramentas (Tools)** para executar tarefas complexas, interagindo constantemente com o usuário através da UI.

---

## 1. O Modelo: Agente Orquestrador com Ferramentas

A arquitetura consiste em um agente principal que, em vez de delegar para outros agentes, utiliza ferramentas especializadas para interagir com sistemas externos (LLMs, banco de dados, linha de comando, etc.).

```mermaid
graph TD
    subgraph "🧠 Cérebro do AIDO (Backend)"
        RootAgent["🤖 Root Agent (Orquestrador)"]
        subgraph "🛠️ Caixa de Ferramentas (Python Tools)"
            T1[analyze_file]
            T2[transcribe_with_sussu]
            T3[generate_manual]
            T4[database_tools]
        end
    end

    UI["🖥️ Frontend (UI)"]
    DB["(PostgreSQL)"]
    Shell["셸 Shell (sussu/whisper)"]
    LLM["LLM (Google)"]

    UI -- "1. Interação do Usuário (AG-UI)" <--> RootAgent
    RootAgent -- "2. Usa Ferramentas" --> T1
    RootAgent -- "..." --> T2
    RootAgent -- "..." --> T3
    RootAgent -- "..." --> T4

    T2 -- "Executa" --> Shell
    T3 -- "Chama" --> LLM
    T4 -- "Consulta/Salva" --> DB
```

--- 

## 2. Componentes Principais

### 🤖 **Root Agent**
-   **O que é?** É o núcleo do backend. Um `LlmAgent` do Google ADK, responsável por manter o estado da conversa, entender a intenção do usuário e orquestrar a execução das ferramentas para cumprir os objetivos.

### 🛠️ **A Caixa de Ferramentas (Tools)**
Estas são funções Python que o `Root Agent` pode chamar. Elas são o "braço" do agente para interagir com o mundo.

-   **`analyze_file`**: 
    -   **Função**: Recebe o caminho de um arquivo de mídia e usa `ffprobe` (do ffmpeg) para extrair metadados como duração, formato e codecs.
    -   **Saída**: Retorna um dicionário estruturado com as informações do arquivo.

-   **`transcribe_with_sussu`**:
    -   **Função**: Executa a ferramenta de linha de comando `whisper` (do projeto `sussu`) em um arquivo de mídia local.
    -   **Saída**: Retorna o texto da transcrição como uma string.

-   **`generate_manual`**:
    -   **Função**: Recebe um texto longo (a transcrição) e usa um LLM (Google) para reestruturá-lo em um manual técnico bem formatado.
    -   **Saída**: Retorna o manual em formato Markdown.

-   **`database_tools`**:
    -   **Função**: Um conjunto de funções para interagir com o banco de dados PostgreSQL (ex: `create_project`, `get_project`, `save_project_state`).
    -   **Saída**: Depende da operação (retorna dados ou confirmação).

---

## 3. O Fluxo de Trabalho Chave: Human-in-the-Loop (HITL)

Este é o fluxo mais importante da nova arquitetura, garantindo que o usuário tenha controle total sobre processos demorados. A comunicação entre o Agente e a UI é fundamental.

```mermaid
sequenceDiagram
    participant User
    participant Frontend
    participant Agent
    participant Tools

    User->>Frontend: 1. Faz upload do arquivo
    Frontend->>Agent: 2. Notifica sobre novo arquivo
    Agent->>Tools: 3. Chama analyze_file(caminho_do_arquivo)
    Tools-->>Agent: 4. Retorna metadados (duração, etc.)
    Agent->>Frontend: 5. Envia comando: {"action": "request_confirmation", ...}
    Frontend->>User: 6. Renderiza card de confirmação com os dados
    User->>Frontend: 7. Clica em "Confirmar"
    Frontend->>Agent: 8. Envia evento: {"user_response": "confirmed", ...}
    Agent->>Tools: 9. Chama transcribe_with_sussu(...)
    Tools-->>Agent: 10. Retorna texto da transcrição
    Agent->>Tools: 11. Chama generate_manual(transcrição)
    Tools-->>Agent: 12. Retorna conteúdo do manual
    Agent->>Frontend: 13. Envia manual para a UI
    Frontend->>User: 14. Exibe o manual no editor
```
