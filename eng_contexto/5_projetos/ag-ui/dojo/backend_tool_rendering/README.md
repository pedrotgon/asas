# 🖼️ Backend Tool Rendering

## What This Demo Shows

This demo showcases how a frontend can provide a custom, rich rendering for the results of a tool that executes on the **backend**.

-   **Backend Tool:** The Python ADK agent has a tool (`get_weather`) that calls an external weather API.
-   **Custom Frontend Rendering:** The frontend defines a `render` function within a `useCopilotAction` hook. This function receives the result from the backend tool and displays it in a custom `WeatherCard` component, instead of just showing plain text.
-   **Seamless Handoff:** The agent calls its backend tool, and the result is seamlessly passed to the frontend's custom rendering logic.

## How It Works

1.  The user asks for the weather in a specific location.
2.  The request goes to the Python backend.
3.  The ADK agent executes its local `get_weather` tool, which calls a public weather API.
4.  The weather data is returned to the CopilotKit framework.
5.  The framework sends the result to the `render` function defined in the `useCopilotAction` on the frontend.
6.  The `render` function displays the data in the custom `<WeatherCard>` React component.

## ✨ Key Takeaway

This pattern allows you to separate logic from presentation. Your backend agent can focus on complex data retrieval and processing, while the frontend is responsible for creating a beautiful and interactive visualization of the results.
