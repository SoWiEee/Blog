# AGENTS.md

Guidance for working on noblog-starter. Keep changes consistent with the existing static architecture and restrained editorial design.

## Project overview

noblog-starter is the static site starter for [noblog](https://github.com/humbornjo/noblog). Astro generates every page at build time; there is no application server or client-side router. Markdown routes, RSS, and metadata must keep working without JavaScript.

The visual identity is "liquid glass on paper": the warm paper page and its typography (local Arimo for interface and Markdown text, Hack for terminal accents and metadata, local Iosevka for inline code, Geist Mono for code blocks) carry the content, and every control and overlay is Glisse liquid glass: rounded, frosted, lit at the rim and answering a press. Article prose stays plain paper. Prefer space and typography over decoration; motion comes from the glass itself, never from extra entrance animation.

The bundled Hack and Iosevka webfonts are subset to keep the payload small. Preserve their default OpenType features and character coverage when regenerating them; do not replace them with full upstream files without checking the size budget.

Code blocks that name a language use [Geist Mono Highlight](https://geist-mono-highlight.vercel.app/), a colour font that does the syntax highlighting itself, so Shiki is off (`syntaxHighlight: false`). Its colours are the `--code-light` and `--code-dark` `@font-palette-values` in `global.css`. Never subset it: the highlighter lives in its GSUB table. It is slow to shape, so each block waits with `content-visibility: auto` and reserves its height from the `--lines` count set in `satteri-code-title.js`. `text` blocks and blocks without a language use plain Geist Mono.

Iansui (芫荽) is subset to the characters the site's source uses. The full font lives in `fonts-src/` and is never served; after adding content with new CJK characters, run `pnpm fonts:iansui` (Python with fonttools and brotli) and commit the regenerated `public/fonts/Iansui-Regular.woff2`. Missing glyphs fall back to LINE Seed TW.

Dithered photos in posts come from `pnpm images:dither <photo> <name>` (Pillow), which writes a 1-bit alpha mask to `public/images/dither/`; Markdown embeds it as `<figure class="dither">` with a `--dither` URL, and `global.css` inks it in the foreground colour, inverting the mask in dark mode.

## Stack and commands

- Astro 7 with static output and `@astrojs/svelte`.
- Svelte 5 runes for interactive islands and reusable presentational components.
- TypeScript in strict mode.
- Tailwind CSS 4 through `@tailwindcss/vite`, with CSS-first theme tokens.
- shadcn-svelte source components built on Bits UI, with Lucide and Material Symbols icons through Iconify and unplugin-icons.
- pnpm with the checked-in lockfile and `pnpm-workspace.yaml` overrides.

```sh
pnpm install
pnpm dev
pnpm build          # astro check && astro build; required before finishing structural changes
pnpm preview        # serve the production build for browser verification
pnpm format
pnpm format:check
```

There is no dedicated unit-test or lint script. Biome formats source CSS/JS/TS and root JSON/MJS/TS; `.astro` and `.svelte` components are outside automated formatting. Markdown and vendored `.claude` skills are intentionally excluded. Keep dependency overrides in `pnpm-workspace.yaml`; pnpm 12 does not read `package.json#pnpm.overrides`.

## Source map

- `src/pages/`: static routes, authored posts under `posts/`, and RSS.
- `src/layouts/`: document shell, metadata/theme bootstrap, and Markdown article layout.
- `src/components/`: static Astro header, footer, and page-heading components.
- `src/lib/components/site/`: site-specific Svelte components.
- `src/lib/components/ui/`: locally adapted shadcn-svelte primitives and their barrels.
- `src/lib/glisse/`: the vendored Glisse liquid-glass port (`glass.svelte`, `button.svelte`, `segmented-control.svelte`, `lens.svelte.ts` and `static.ts` for starting glass, `internal/`, `glass.css`, MIT `LICENSE`); `internal/` and `glass.css` are excluded from Biome so they stay diffable against upstream.
- `src/lib/attachments/`: browser-safe Svelte attachments, including shared TOC scroll-edge fades.
- `src/lib/posts.ts`: build-time post/tag discovery and serializable summaries.
- `src/lib/github-contributions.ts`: build-time fetch of the public GitHub contribution calendar for About's `ContributionGraph`; it returns null on any failure so the build never depends on GitHub.
- `src/lib/portfolio.ts`: the Portfolio works, rendered as the `/portfolio/` overview grid and one page each at `src/pages/portfolio/[id].astro`. Their pictures in `src/assets/portfolio/` are Blender renders on a transparent ground, so one file serves both themes; `scripts/portfolio-scenes.py` holds the seven scenes and the render command.
- `src/components/TitleText.astro`: breaks a title between Chinese words, for `PageHeading`, article titles and the pinned post.
- `src/lib/satteri-noblog-summary.js`: inline Markdown parsing and responsive label wrapping for disclosure summaries.
- `src/lib/types.ts`: shared frontmatter and serializable data contracts.
- `src/lib/server-utils.ts`: Node-only filesystem and URL utilities.
- `src/lib/utils.ts`: browser-safe utilities shared by hydrated components.
- `src/scripts/article.ts`: article-only overflow, keyboard, copy, and disclosure behavior.
- `src/scripts/custom-scrollbar.ts`: shared page/code scrollbar geometry and pointer handling.
- `src/scripts/page-scrollbar.ts`: document scrollbar bootstrap and native-scrollbar fallback.
- `src/scripts/static-glass.ts`: starts Glisse glass on static markup marked `data-glass`.
- `src/styles/global.css`: Tailwind entry point, semantic tokens, shared layout primitives, and global content styles.
- `tailwind.config.mjs`: the detailed typography/prose specification retained through `@config`.
- `public/`: local webfonts, favicons, and the authored `selfie.md` home-page content.
- `asset/`: README screenshots; refresh only from a visually reviewed final build.

## Content and routing invariants

- Write posts as top-level Markdown files in `src/pages/posts/` using the frontmatter documented in the README. Preserve existing article URLs and the `MarkdownPostLayout.astro` contract.
- Blog, tag, and search discovery is deliberately shallow: `src/lib/posts.ts` uses eager raw `import.meta.glob("@/pages/posts/*.md", { query: "?raw", import: "default" })` and parses YAML frontmatter without evaluating article layouts. Do not broaden it to `**`, migrate to content collections without an explicit request, or import rendered Markdown modules from global chrome—the article → layout → header → post glob path otherwise creates a circular import on direct article loads.
- Nested notes remain directly routable but excluded from the blog index, tags, search, and RSS.
- RSS has its own shallow `./posts/*.{md,mdx}` discovery in `src/pages/rss.xml.js`. Preserve its membership when changing shared post logic.
- Generate base-aware links with the existing URL helper. Do not hard-code the production origin or assume a root deployment base.

## Astro and Svelte architecture

- Use Astro for routes, layouts, static content, metadata, and build-time discovery.
- Use Svelte only where component composition or browser behavior is useful. Hydrate interactive islands explicitly; keep primary content in server-rendered HTML.
- Search and theme controls stay hidden until mounted. All posts, article content, navigation, and tag links must remain readable without JavaScript.
- Pass only plain serializable DTOs such as `PostSummary` from Astro to Svelte. Never pass `MarkdownInstance`, filesystem paths, or Node objects into a hydrated component.
- Keep `server-utils.ts` and other Node-only imports out of browser dependency graphs. `utils.ts` must remain browser-safe.
- Keep rendered Markdown and MathJax DOM outside Svelte hydration. MathJax and article scripts belong only to article pages.
- Delete superseded components and scripts rather than retaining compatibility wrappers.

## Svelte and shadcn-svelte conventions

- Name every `.svelte` file in kebab-case, for example `blog-explorer.svelte` and `theme-toggle.svelte`. Imported component identifiers remain PascalCase.
- Use Svelte 5 runes: `$props`, `$state`, `$derived`, and `$bindable` where appropriate. Avoid legacy `$:` assignments, `on:` directives, and `<slot>`-based new code.
- Use `$derived` for computed state. Reserve `$effect` for external synchronization that cannot be handled by an event, attachment, or binding.
- Use keyed `{#each}` blocks with stable unique keys. Do not use array indexes as keys.
- Use existing shadcn-svelte primitives before creating custom controls. Follow `components.json` aliases and the established barrel-import style.
- Components in `src/lib/components/ui/` contain intentional editorial and Bits UI compatibility adaptations. Do not regenerate, update, or overwrite them blindly; review local changes first.
- Let Bits UI provide keyboard behavior and ARIA semantics. In particular, single-select toggle groups use radio semantics; do not add conflicting `aria-pressed` attributes.
- Run the Svelte autofixer on every new or modified Svelte component, using the installed Svelte version:

  ```sh
  npx @sveltejs/mcp svelte-autofixer path/to/component.svelte --svelte-version 5.57.2
  ```

## Styling and theming

- Tailwind is configured through Vite and `src/styles/global.css`; do not reintroduce PostCSS configuration.
- Reuse semantic tokens such as `bg-background`, `text-foreground`, `text-muted-foreground`, `text-primary`, `border-border`, and `border-input`. Add a role token when an existing role does not fit rather than borrowing an unrelated token.
- Style roles: modern and quiet by default; handwriting only where the author's own voice speaks.
  - Arimo, Hack, Iosevka, and Geist Mono carry body text, navigation, metadata, tags, and code.
  - Bricolage Grotesque (`--font-editorial`) is the display face: the home wordmark, page titles (`PageHeading`), article titles, section and list headings. Sizes come from one ramp in `global.css`: `--text-display` (page titles), `--text-title` (article titles), `--text-section` (section headings), with prose h1/h2/h3 (posts use `#` for sections) at 1.75/1.5/1.25rem. Do not add other display or serif faces.
  - Iansui (`--font-iansui`) is reserved for personal voice: post excerpts, the home tagline, About/Portfolio reflections, Portfolio work titles, and `<aside class="reflection">` asides in Markdown. Do not use it for body text, code-adjacent content, or controls.
  - One accent: `--primary` blue. Do not introduce page-specific accent hues.
  - Glass is Glisse's liquid glass (`src/lib/glisse/`: a Svelte port of the MIT React library, its optics vendored unchanged but for the two React hooks, now `refract()` and `press()`; `glass.css` loads in the `components` layer from `global.css`). Every control and overlay is made of it: buttons, inputs, the search dialog, the mobile menu, the theme switch, tags, and the footer, TOC, highlight and Portfolio panels. Use `<Glass>` or the ported Glisse components in Svelte; static Astro markup takes the `lg-glass` class and starts `refract()` from a script after first paint: mark it `data-glass` (`data-glass="press"` for a control) and `src/scripts/static-glass.ts` starts it on every BaseLayout page. The theme switch is Glisse's segmented control (`segmented-control.svelte`, light/dark/system). Glisse's `--lg-*` colour tokens are mapped to the site's in `global.css`; tokens Glisse's script reads (`--lg-edge`, `--lg-tint`, `--lg-*-shine`) must stay plain colours, never `light-dark()`. Glass must keep its opaque fallback for missing support, `prefers-reduced-transparency` and `prefers-contrast: more`.
  - The warm paper background is shared by every page, the home page included. The artwork behind it fills the home page but keeps to the margins on every `BaseLayout` page (`body.margin-art`), so text never sits on it; running prose holds a 38em measure.
- Controls and glass surfaces are rounded, their shape set by `border-radius` (Glisse bends light along it); content stays unboxed. Avoid heavy shadows beyond the glass's own, and manual `dark:` color branches.
- Use `gap-*` for spacing, `size-*` for equal dimensions, `cn()` for conditional classes, and logical properties for direction-dependent layout.
- Transition only named properties, restrict hover styling to hover-capable pointers, and honor reduced motion.
- Theme initialization has two coordinated parts: the early inline bootstrap in `src/layouts/Head.astro` prevents flashes, and `theme-toggle.svelte` owns interaction after hydration. Do not duplicate either responsibility.
- Persist only `light`, `dark`, or `system` in `localStorage.theme`. Explicit themes set `data-theme`; system removes it. `light-dark()` supplies live system colors without another media-query listener.
- Suppress transitions during theme changes using the existing `data-theme-switching` mechanism.

## Accessibility and responsive behavior

- Preserve semantic landmarks, heading order, real links, labelled controls, the skip link, and visible keyboard focus.
- Never hide primary content behind an entrance animation or require JavaScript to reveal it.
- Search must retain a useful live result count, a named empty state, and a clear action that restores input focus.
- Wide code, tables, and MathJax may scroll locally, but must not cause page-level overflow and must remain keyboard reachable.
- Verify changes at 320px and with 200% text sizing. Check both themes, mobile and desktop, reduced motion, and no-JavaScript behavior when relevant.

## Verification and delivery

1. Run the Svelte autofixer for changed Svelte files.
2. Run `pnpm format:check` and `pnpm build`.
3. Serve the production build with `pnpm preview` and exercise the changed interface in a real browser; do not treat typechecking as behavioral verification.
4. For discovery or routing changes, inspect the generated route manifest and confirm top-level/nested/RSS/tag membership explicitly.
5. Review screenshots before updating `asset/preview_*.png`.
6. Check `git diff --check` and confirm no unintended changes under `src/pages/posts/**` or `public/selfie.md`.
7. Report checks actually run and any remaining warnings honestly. Do not commit or push unless the user asks.
