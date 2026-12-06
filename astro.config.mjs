import { defineConfig } from "astro/config";

export default defineConfig({
  site: "https://gauden.net",
  output: "static",
  trailingSlash: "always",
  markdown: {
    drafts: true,
  },
});
