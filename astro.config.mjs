import { defineConfig } from "astro/config";
import svelte from "@astrojs/svelte";
import { satteri } from "@astrojs/markdown-satteri";
import tailwindcss from "@tailwindcss/vite";
import Icons from "unplugin-icons/vite";
import satteriNoblogSummary from "./src/lib/satteri-noblog-summary.js";
import satteriCodeTitle from "./src/lib/satteri-code-title.js";

const base = process.env.BASE_PATH || "/";
const codeTitle = satteriCodeTitle();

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
  // Markdown images get a srcset so phones never download the full-size original.
  image: { layout: "constrained" },
  markdown: {
    processor: satteri({
      features: {
        rawHtml: true,
      },
      mdastPlugins: [codeTitle.mdast],
      hastPlugins: [codeTitle.hast, satteriNoblogSummary()],
    }),
    // Geist Mono Highlight colours code blocks itself; token spans would only get in its way.
    syntaxHighlight: false,
  },
});
