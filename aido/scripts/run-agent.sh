#!/bin/bash

# Navigate to the agent directory
cd "$(dirname "$0")/../agent" || exit 1

# Activate the virtual environment if it exists
if [ -d ".venv" ]; then
  # shellcheck source=/dev/null
  source .venv/bin/activate
fi

PORT_VALUE="${AGENT_PORT:-${PORT:-8000}}"

# Run the agent via uvicorn respecting environment configuration
python -m uvicorn agent.agent:app --host 0.0.0.0 --port "${PORT_VALUE}"
