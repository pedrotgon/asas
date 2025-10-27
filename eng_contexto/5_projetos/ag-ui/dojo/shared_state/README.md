# 🔄 Shared State

## What This Demo Shows

This demo demonstrates true, **bi-directional state synchronization** between the frontend and a backend agent. It allows both the user and the AI to collaboratively edit the same data structure in real-time.

-   **Shared Data Object:** A complex `recipe` object is the source of truth.
-   **Frontend Manipulation:** The user can directly edit ingredients, instructions, titles, etc., through the React UI.
-   **Backend Manipulation:** The AI agent can modify the *same* `recipe` object by calling its backend tools (e.g., `generate_recipe` to improve it).
-   **Real-Time Sync:** Changes made on one end are instantly reflected on the other.

## How It Works

1.  **`useCoAgent` Hook:** The frontend uses the `useCoAgent` hook, providing an `initialState`. This hook returns the current `agentState` and a `setAgentState` function.
2.  **Frontend Updates:** When a user changes an ingredient in the UI, the component calls `setAgentState` with the updated recipe object. This change is automatically sent to the backend, updating the agent's internal state.
3.  **Backend Updates:** When the user asks the AI to "improve the recipe", the backend agent calls its `generate_recipe` tool. This tool modifies the recipe object within its own `tool_context.state`.
4.  **Automatic Sync to Frontend:** Because the state is managed by the AG-UI protocol, this change in the backend's state is automatically pushed to the frontend, causing the `agentState` variable in the `useCoAgent` hook to update and the UI to re-render with the new ingredients.

## ✨ Key Takeaway

This pattern goes beyond simple request/response. It creates a **collaborative workspace** shared between the user and the AI. It's ideal for applications where the user and AI are co-editing a document, a design, a plan, or any complex data structure.
