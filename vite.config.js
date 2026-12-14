
import { defineConfig } from "vite";

export default defineConfig({
    build: {
        outDir: "static/dist",
        emptyOutDir: false,

        rollupOptions: {
            input: "static/js/animation.js",

            output: {
                format: "es",
                entryFileNames: "animation.js"
            }
        }
    }
});
