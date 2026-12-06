# Blog

A static Astro blog with Markdown articles, tag filtering, search, and RSS. The home page is a small pixel game: a night street whose doors lead to About, Portfolio, Blog, Archive, and Search, each of which opens with its own pixel room.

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

For a handwritten personal aside inside a post, wrap Markdown in a reflection block (keep the blank lines):

```html
<aside class="reflection">

這次最大的收穫是……

</aside>
```

Top-level Markdown posts appear in the blog index, search, tags, and RSS. Add article images to `public/` and edit `public/selfie.md` for the About page.

## Pixel scenes

The street and the rooms run on a vendored copy of the pixelcore WebGL2 engine in `src/game/engine/` (see its README for the local patch). They load after the page has painted. Without JavaScript or WebGL2, or with reduced motion requested, each scene shows its still image instead, and every door is also a real link in the page.

- Walk with the arrow keys, or click where to go; press Enter or ↑ at a door. On subpages, click the room first so the arrow keys do not scroll the page.
- The scenes are generated from Python briefs in `art/` (`art/home-street/make_brief.py`, `art/rooms/make_briefs.py`). Regenerating plans and stills needs the pixelcore skill in `.claude/skills/pixelcore` and Chromium; see `AGENTS.md`.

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
  - [iansui](https://github.com/ButTaiwan/iansui)
  - Cubic 11 (pixel interface face, see `public/fonts/Cubic11-LICENSE.txt`)
- Pixel engine: pixelcore (MIT, vendored in `src/game/engine/`)
- Style: [Terminimal](https://github.com/pawroman/zola-theme-terminimal/) and [astro-nano](https://github.com/markhorn-dev/astro-nano)
- Math rendering: [MathJax](https://docs.mathjax.org/en/latest/web/configuration.html)
- License: [MIT](./LICENSE)
