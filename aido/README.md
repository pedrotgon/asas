# AIDO – CopilotKit <> ADK Starter

Starter template for building AI agents with Google's [ADK](https://google.github.io/adk-docs/) and [CopilotKit](https://copilotkit.ai). The project now follows the [12-Factor](https://12factor.net/) methodology for predictable deployments.

## Prerequisites
- Node.js 18+
- Python 3.12+
- Google Makersuite API key (https://makersuite.google.com/app/apikey)
- Package manager of your choice (`pnpm`, `npm`, `yarn`, or `bun`)

## Getting Started
1. Install JavaScript dependencies:
   ```bash
   pnpm install        # or: npm install / yarn install / bun install
   ```
2. Install Python dependencies for the agent:
   ```bash
   pnpm install:agent  # or: npm run install:agent / yarn install:agent / bun run install:agent
   ```
3. Export required environment variables (see below). Example for a local Unix shell:
   ```bash
   export GOOGLE_API_KEY="your-google-api-key"
   export AGENT_BASE_URL="http://localhost:8000/"
   export AIDO_APP_NAME="aido_app"
   export AIDO_USER_ID="local_user"
   export AIDO_SESSION_TIMEOUT_SECONDS="3600"
   export AIDO_USE_IN_MEMORY_SERVICES="true"
   ```
   On Windows PowerShell, use:
   ```powershell
   setx GOOGLE_API_KEY "your-google-api-key"
   setx AGENT_BASE_URL "http://localhost:8000/"
   ```
4. Run the services. In development you can use the bundled scripts:
   ```bash
   pnpm dev            # starts both UI and agent (uses concurrently)
   ```
   For production-style runs, start each process explicitly (mirrors the `Procfile`):
   ```bash
   npm run build && npm run start          # web process
   python -m uvicorn agent.agent:app --host 0.0.0.0 --port 8000  # agent process
   ```

## Configuration
All configuration lives in environment variables:

| Variable | Purpose | Default |
|----------|---------|---------|
| `GOOGLE_API_KEY` | Required by the ADK agent to call Google APIs | _none_ |
| `AGENT_BASE_URL` | URL used by the Next.js API route to reach the agent | `http://localhost:8000/` |
| `AIDO_APP_NAME` | ADK application name (helps separate deployments) | `aido_app` |
| `AIDO_USER_ID` | Logical user identifier for the ADK session | `demo_user` |
| `AIDO_SESSION_TIMEOUT_SECONDS` | Session timeout passed to ADK | `3600` |
| `AIDO_USE_IN_MEMORY_SERVICES` | Set to `false` to disable in-memory stores in production | `true` |
| `AGENT_PORT` | Used by the `Procfile` agent command | `8000` |

Add a `.env.example` file (or use infrastructure secrets management) to document desired defaults without committing secrets.

## Process Model
The repository includes a `Procfile` describing the two long-lived processes:
```
web: npm run start
agent: python -m uvicorn agent.agent:app --host 0.0.0.0 --port ${AGENT_PORT:-8000}
```
This allows platforms such as Heroku or Render to orchestrate both processes, and mirrors how you should scale them horizontally (each process type can run one or more instances).

## Available Scripts
- `dev` / `dev:debug` – Run web and agent together (with optional verbose logging)
- `dev:ui` – Run only the Next.js UI
- `dev:agent` – Run only the agent FastAPI service
- `build` – Production build for the Next.js app
- `start` – Serve the built Next.js app
- `lint` – Execute ESLint checks
- `install:agent` – Create a virtualenv in `agent/.venv` and install pinned Python dependencies

## Frontend Overview
- UI entry point: `src/app/page.tsx`
- Copilot runtime endpoint: `src/app/api/copilotkit/route.ts`
- Main component: `src/app/components/AIDOInterface.tsx`

## Operational Notes
- The agent exposes a FastAPI app and should normally be run via `uvicorn`.
- For production, configure `AIDO_USE_IN_MEMORY_SERVICES=false` and provide the required ADK backing services (Redis, Firestore, etc.).
- Logs are emitted to stdout/stderr to support log aggregation systems (12-Factor log factor).

## Troubleshooting
- **Agent connection issues**: Confirm both processes are running, `AGENT_BASE_URL` matches the agent host, and `GOOGLE_API_KEY` is set.
- **Python dependency mismatches**: Re-run `npm run install:agent` to recreate the virtualenv using the pinned `agent/requirements.txt`.
- **Environment drift**: Review the configuration table above and make sure environment variables are defined in both development and production targets.
