import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";

export default defineConfig({
  plugins: [react()],
  server: {
    port: 3000,
    // The browser uses one origin, as it does behind nginx in production.
    proxy: {
      "/api": {
        target: process.env.API_PROXY_TARGET || "http://localhost:8003",
        changeOrigin: true,
        ws: true,
      },
    },
  },
});
