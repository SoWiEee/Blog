# Blog

A static Astro blog with Markdown articles, tag filtering, search, and RSS.

## Local development

Use Node.js 24 or newer and pnpm.

```sh
pnpm install
pnpm dev
```

## Write a post

Create a file such as `src/pages/posts/my-first-post.md` with the following frontmatter and your article below it. The filename sets the URL, for example `/posts/my-first-post`.

```md
---
layout: ../../layouts/MarkdownPostLayout.astro
title: "My first post"
pubDate: "2026-12-02"
tags: ["writing"]
description: "A short summary of the article."
---

Start writing here.
```

Add `pinned: true` to a post's frontmatter to feature it in the home page's Pinned Issue. If several posts are pinned, the newest one is selected. Without a pinned post, the home page uses the latest article. Pinning only affects the home page, so the blog, archive, search, and RSS keep their chronological order.

For a handwritten personal aside inside a post, wrap Markdown in a reflection block (keep the blank lines):

```html
<aside class="reflection">這次最大的收穫是……</aside>
```

Top-level Markdown posts appear in the blog index, search, tags, and RSS. Add article images to `public/` and edit `public/selfie.md` for the introduction at the top of the Portfolio page.

## Build and preview

```sh
pnpm build
pnpm preview
```

The static site builds into `dist/`. The default site URL is `http://localhost:4321`. Astro reads `SITE_URL` and `BASE_PATH` from the environment when provided.

## Resources

- Fonts
  - [Arimo](https://fonts.google.com/specimen/Arimo)
  - [Bricolage Grotesque](https://fonts.google.com/specimen/Bricolage+Grotesque?preview.script=Latn)
  - [Iosevka](https://typeof.net/Iosevka/)
  - [Geist Mono](https://github.com/vercel/geist-font) and [Geist Mono Highlight](https://geist-mono-highlight.vercel.app/)
  - [iansui](https://github.com/ButTaiwan/iansui)
- Style: [Terminimal](https://github.com/pawroman/zola-theme-terminimal/) and [astro-nano](https://github.com/markhorn-dev/astro-nano)
- Controls: [UI SDK](https://ui-sdk.dev/) parts for Svelte (Apache-2.0) with the look of [uispace](https://uispace.dev/) (MIT), in `src/styles/uispace.css`
- Math rendering: [MathJax](https://docs.mathjax.org/en/latest/web/configuration.html)
- License: [MIT](./LICENSE)
