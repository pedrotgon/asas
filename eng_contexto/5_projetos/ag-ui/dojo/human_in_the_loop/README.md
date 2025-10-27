# ✋ Human in the Loop

## What This Demo Shows

This demo implements a critical pattern for agentic workflows: **Human-in-the-Loop (HITL)**, where the agent pauses its execution to ask for user approval or modification before proceeding.

-   **Task Planning:** The agent's primary job is to break down a user's request (e.g., "plan a trip to mars") into a series of steps by calling a frontend tool.
-   **User Review & Modification:** A special hook, `useHumanInTheLoop`, is used on the frontend. Its `render` function displays a custom UI that allows the user to review the steps, disable the ones they don't like, and then explicitly **Confirm** or **Reject** the plan.
-   **Conditional Execution:** The agent's execution is paused until it receives the user's decision. It will only proceed with the steps that the user left enabled.

## How It Works

1.  The user asks the agent to plan a task.
2.  The backend agent calls the `generate_task_steps` tool, which is defined on the frontend.
3.  The `useHumanInTheLoop` hook intercepts this tool call and renders the approval UI (`StepsFeedback` component).
4.  The agent's execution is now **paused**, waiting for the `respond` function to be called.
5.  The user reviews the steps, toggles them on or off, and clicks "Confirm".
6.  The `handleConfirm` function in the UI calls `respond({ accepted: true, steps: ... })`.
7.  The agent in the backend receives this payload, unpauses, and continues its execution using only the approved steps.

## ✨ Key Takeaway

This pattern is essential for building reliable and controllable agents. It provides a clear mechanism for an agent to delegate a decision to a human, ensuring that the agent doesn't proceed with an incorrect or undesirable plan. This is crucial for tasks that have real-world consequences.
