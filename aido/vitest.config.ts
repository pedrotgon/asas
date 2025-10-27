import { defineConfig } from "vitest/config";

export default defineConfig({
  test: {
    environment: "jsdom",
    globals: true,
    setupFiles: ["./vitest.setup.ts"],
    css: false,
    env: {
        VITEST: "true",
    },
  },
  esbuild: {
    jsx: "automatic",
    jsxImportSource: "react",
  },
});
