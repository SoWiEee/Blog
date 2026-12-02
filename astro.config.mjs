import { defineConfig, passthroughImageService } from "astro/config";
import svelte from "@astrojs/svelte";
import { satteri } from "@astrojs/markdown-satteri";
import tailwindcss from "@tailwindcss/vite";
import Icons from "unplugin-icons/vite";
import satteriNoblogSummary from "./src/lib/satteri-noblog-summary.js";

const base = process.env.BASE_PATH || "/";

// https://astro.build/config
export default defineConfig({
  integrations: [svelte()],
  vite: {
    resolve: {
      alias: {
        "@icons": "~icons",
      },
    },
    plugins: [tailwindcss(), Icons({ compiler: "svelte" })],
  },
  compressHTML: true,
  site: process.env.SITE_URL || "http://localhost:4321",
  base,
  prefetch: {
    prefetchAll: true,
  },
  image: {
    service: passthroughImageService(),
  },
  markdown: {
    processor: satteri({
      features: {
        rawHtml: true,
      },
      hastPlugins: [satteriNoblogSummary()],
    }),
    shikiConfig: {
      theme: "css-variables",
    },
  },
});
