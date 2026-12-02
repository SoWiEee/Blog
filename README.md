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

Top-level Markdown posts appear in the blog index, search, tags, and RSS. Add article images to `public/` and edit `public/selfie.md` for the About page.

## Build and preview

```sh
pnpm build
pnpm preview
```

The static site builds into `dist/`. The default site URL is `http://localhost:4321`. Astro reads `SITE_URL` and `BASE_PATH` from the environment when provided.

## GitHub Pages preview

The repository's [deployment workflow](.github/workflows/deploy.yml) builds the Markdown site for `https://SoWiEee.github.io/Blog/`. It runs automatically on every push to `main`; you can also start it manually from **Actions → Deploy to GitHub Pages → Run workflow**. The workflow uses Node.js 24 and pnpm 10.12.4 and deploys the generated `dist/` directory.

In the repository's **Settings → Pages**, choose **GitHub Actions** as the build and deployment source. Push the site files and workflow to `main` to deploy automatically, or start a deployment manually from **Actions**. Once the deployment succeeds, visit [SoWiEee.github.io/Blog](https://SoWiEee.github.io/Blog/).

The workflow reads the site's origin and base path from GitHub Pages, so a repository name or domain change does not require editing deployment variables. The local draft archive under `src/drafts/` is ignored by Git.

## References

- Fonts: [Arimo](https://fonts.google.com/specimen/Arimo), [Hack](https://sourcefoundry.org/hack/), and [Iosevka](https://typeof.net/Iosevka/). The bundled Hack and Iosevka files are subset to keep the page payload small; extend the subsets if you add content in new character ranges.
- Style: [Terminimal](https://github.com/pawroman/zola-theme-terminimal/) and [astro-nano](https://github.com/markhorn-dev/astro-nano)
- Math rendering: [MathJax](https://docs.mathjax.org/en/latest/web/configuration.html)
- License: [MIT](./LICENSE)
