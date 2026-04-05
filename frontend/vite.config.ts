import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    proxy: {
      "/health": "http://localhost:8000",
      "/google-ads": "http://localhost:8000",
      "/keywords": "http://localhost:8000",
    },
  },
});
