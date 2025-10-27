# 🎨 Tool-Based Generative UI

## What This Demo Shows

This demo illustrates an advanced concept where the AI agent doesn't just return text, but generates the **structured data for a rich, complex UI component** that the frontend then renders.

-   **Agent's Task:** The agent is instructed to create a Haiku (in Japanese and English), select a relevant background image from a predefined list, and choose a CSS gradient.
-   **Structured Tool Call:** The agent's *only* job is to call a single frontend tool, `generate_haiku`, and pass all of this information as structured arguments (`japanese: string[]`, `english: string[]`, `image_name: string`, `gradient: string`).
-   **Frontend Rendering:** The `useCopilotAction` hook for `generate_haiku` uses its `render` function to take these arguments and render a complete, beautifully styled `<HaikuCard>` component.

## How It Works

1.  The user asks for a haiku about a topic (e.g., "nature").
2.  The backend ADK agent processes the request, generates the Japanese and English lines, and selects a suitable image and gradient from its instructions.
3.  The agent calls the `generate_haiku` tool, passing the complete `Haiku` object as arguments.
4.  The `useCopilotAction` hook on the frontend receives this tool call.
5.  Instead of just executing a simple function, it passes the `args` to its `render` function.
6.  The `render` function returns a complex React component (`<HaikuCard>`), which is then displayed in the chat history.

## ✨ Key Takeaway

This pattern allows the agent to go beyond text and control the UI in a structured way. The agent is responsible for the **content and data**, while the frontend is responsible for the **presentation**. This is perfect for displaying search results, product information, charts, or any structured data in a custom, visually appealing component.
