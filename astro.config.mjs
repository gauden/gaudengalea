import { defineConfig } from "astro/config";
import { unified } from "@astrojs/markdown-remark";

export default defineConfig({
  site: "https://gauden.net",
  output: "static",
  trailingSlash: "always",
  // Astro 7 defaults to JSX whitespace rules, which drop the space between a
  // word and a link on the next line. Keep the lossless compression.
  compressHTML: true,
  markdown: {
    drafts: true,
    // Keep the remark pipeline so existing posts render as they did in Astro 6.
    processor: unified(),
  },
});
