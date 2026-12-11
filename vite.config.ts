import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    proxy: { '/api': 'http://localhost:4545', '/trabajo': 'http://localhost:4545', '/musica': 'http://localhost:4545' },
  },
  build: { outDir: 'dist', chunkSizeWarningLimit: 3000 },
});
