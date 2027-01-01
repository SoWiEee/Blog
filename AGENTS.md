# AGENTS.md

Guidance for working on noblog-starter. Keep changes consistent with the existing static architecture and restrained editorial design.

## Project overview

noblog-starter is the static site starter for [noblog](https://github.com/humbornjo/noblog). Astro generates every page at build time; there is no application server or client-side router. Markdown routes, RSS, and metadata must keep working without JavaScript.

The visual identity is "soft controls on paper": the warm paper page and its typography (local Arimo for interface and Markdown text, Hack for terminal accents and metadata, local Iosevka for inline code, Geist Mono for code blocks) carry the content, and every control and overlay is a solid, slightly raised surface with a thin border, a lit top edge and a faint shadow, after [uispace](https://uispace.dev/). Article prose stays plain paper. Prefer space and typography over decoration; motion is a short spring that answers an action, never an extra entrance animation.

The bundled Hack and Iosevka webfonts are subset to keep the payload small. Preserve their default OpenType features and character coverage when regenerating them; do not replace them with full upstream files without checking the size budget.

Code blocks that name a language use [Geist Mono Highlight](https://geist-mono-highlight.vercel.app/), a colour font that does the syntax highlighting itself, so Shiki is off (`syntaxHighlight: false`). Its colours are the `--code-light` and `--code-dark` `@font-palette-values` in `global.css`. Never subset it: the highlighter lives in its GSUB table. It is slow to shape, so each block waits with `content-visibility: auto` and reserves its height from the `--lines` count set in `satteri-code-title.js`. `text` blocks and blocks without a language use plain Geist Mono.

Iansui (芫荽) is subset to the characters the site's source uses. The full font lives in `fonts-src/` and is never served; after adding content with new CJK characters, run `pnpm fonts:iansui` (Python with fonttools and brotli) and commit the regenerated `public/fonts/Iansui-Regular.woff2`. Missing glyphs fall back to LINE Seed TW.

Dithered photos in posts come from `pnpm images:dither <photo> <name>` (Pillow), which writes a 1-bit alpha mask to `public/images/dither/`; Markdown embeds it as `<figure class="dither">` with a `--dither` URL, and `global.css` inks it in the foreground colour, inverting the mask in dark mode.

## Stack and commands

- Astro 7 with static output and `@astrojs/svelte`.
- Svelte 5 runes for interactive islands and reusable presentational components.
- TypeScript in strict mode.
- Tailwind CSS 4 through `@tailwindcss/vite`, with CSS-first theme tokens.
- UI SDK parts (`@ui-sdk/svelte`, a beta pinned to an exact version) for the theme switch, search palette, mobile menu, tooltips, hover cards and image lightbox; shadcn-svelte source components built on Bits UI for the rest. Icons are Keyline (two-tone for entry markers, plain beside text) and Simple Icons for brand marks, through Iconify and unplugin-icons; Astro pages take them from `src/lib/icons.ts` with `Icon.astro`.
- pnpm with the checked-in lockfile and `pnpm-workspace.yaml` overrides.

```sh
pnpm install
pnpm dev
pnpm build          # astro check && astro build; required before finishing structural changes
pnpm preview        # serve the production build for browser verification
pnpm format
pnpm format:check
```

There is no dedicated unit-test or lint script. Vite+ (`vp fmt`, set up in `vite.config.ts`) formats everything, `.astro` and `.svelte` components included; posts, `public/selfie.md` and vendored `.claude` skills are intentionally excluded. The pre-commit hook runs `vp check --fix` on staged files. The formatter can move an inline link's text onto its own line, which underlines a trailing space: give such links `inline-block`. Keep dependency overrides in `pnpm-workspace.yaml`; pnpm 12 does not read `package.json#pnpm.overrides`.

## Source map

- `src/pages/`: static routes, authored posts under `posts/`, and RSS.
- `src/layouts/`: document shell, metadata/theme bootstrap, and Markdown article layout.
- `src/components/`: static Astro header, footer, and page-heading components.
- `src/lib/components/site/`: site-specific Svelte components.
- `src/lib/components/ui/`: locally adapted shadcn-svelte primitives and their barrels.
- `src/styles/uispace.css`: uispace's look for the parts this site uses, in the site's colours; all its rules are scoped to `us-` classes.
- `src/lib/attachments/`: browser-safe Svelte attachments, including shared TOC scroll-edge fades.
- `src/lib/posts.ts`: build-time post/tag discovery and serializable summaries.
- `src/lib/github-contributions.ts`: build-time fetch of the public GitHub contribution calendar for About's `ContributionGraph`; it returns null on any failure so the build never depends on GitHub.
- `src/lib/portfolio.ts`: the Portfolio works. `/portfolio/` is one scroll through the author (`public/selfie.md`), experience and awards, the works with the first one featured, recent posts and contact; each work also has a page at `src/pages/portfolio/[id].astro`. Their pictures in `src/assets/portfolio/` are Blender renders on a transparent ground, so one file serves both themes; `scripts/portfolio-scenes.py` holds the seven scenes and the render command.
- `src/lib/experience.ts`: Portfolio's experience, awards and certificates; each entry restates something a published post says.
- `src/lib/components/site/work-explorer.svelte`: the Portfolio's works, server-rendered in full and hydrated to filter them by field; it takes `WorkSummary` DTOs.
- `src/lib/components/site/image-lightbox.svelte`: wraps each Markdown image in a button on article pages and opens it in a dialog; the images stay plain `<img>` without JavaScript.
- `src/lib/components/site/copy-button.svelte`: the code blocks' copy button, mounted by `article.ts`.
- `src/lib/components/site/post-link.svelte`: a link to a post with a hover card, for the Portfolio's entries.
- `src/components/TitleText.astro` and `src/lib/title-words.ts`: breaks a title between Chinese words, for `PageHeading`, article titles and the pinned post.
- `src/lib/satteri-noblog-summary.js`: inline Markdown parsing and responsive label wrapping for disclosure summaries.
- `src/lib/types.ts`: shared frontmatter and serializable data contracts.
- `src/lib/server-utils.ts`: Node-only filesystem and URL utilities.
- `src/lib/utils.ts`: browser-safe utilities shared by hydrated components.
- `src/scripts/article.ts`: article-only overflow, keyboard, copy, and disclosure behavior.
- `src/scripts/name-stage.ts`: the Portfolio name, whose portrait hops onto the letter under the pointer; still until then, and off with reduced motion.
- `src/scripts/custom-scrollbar.ts`: shared page/code scrollbar geometry and pointer handling.
- `src/scripts/page-scrollbar.ts`: document scrollbar bootstrap and native-scrollbar fallback.
- `src/styles/global.css`: Tailwind entry point, semantic tokens, shared layout primitives, and global content styles.
- `tailwind.config.mjs`: the detailed typography/prose specification retained through `@config`.
- `public/`: local webfonts, favicons, and the authored `selfie.md`, the introduction that opens the Portfolio page.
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
- Use UI SDK parts or existing shadcn-svelte primitives before creating custom controls. Follow `components.json` aliases and the established barrel-import style.
- Components in `src/lib/components/ui/` contain intentional editorial and Bits UI compatibility adaptations. Do not regenerate, update, or overwrite them blindly; review local changes first.
- Let UI SDK and Bits UI provide keyboard behavior and ARIA semantics. In particular, single-select toggle groups use radio semantics; do not add conflicting `aria-pressed` attributes.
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
  - Iansui (`--font-iansui`) is reserved for personal voice: post excerpts, the home tagline, Portfolio reflections, Portfolio work titles, and `<aside class="reflection">` asides in Markdown. Do not use it for body text, code-adjacent content, or controls.
  - One accent: `--primary` blue. Do not introduce page-specific accent hues.
  - Controls and panels take uispace's look from `src/styles/uispace.css`: `us-button` for buttons, `us-surface` for panels (footer, TOC, Portfolio tiles, the scrolled header), `us-field` for text fields, `us-timeline` for the Portfolio's experience and awards, `us-badge` for tags, `us-empty` for searches without results, `us-tooltip`, `us-hover-card` and `us-lightbox`, `us-segmented`, `us-palette` and `us-drawer` for the theme switch, search palette and mobile menu. Interactive ones are UI SDK parts from `@ui-sdk/svelte`; static markup only takes the class and needs no script. Do not import UI SDK's `web.css` or `@uispace/theme`: both restyle bare `a`, `code`, `kbd` or other parts site-wide. To add a part, copy just its rules into `uispace.css`, mapped to the site's tokens. Keep the TOC's own component: uispace's uses buttons, which don't work without JavaScript.
  - The warm paper background is shared by every page, the home page included. The artwork behind it fills the home page but is strongest at the margins on every `BaseLayout` page (`body.margin-art`), fading to under half strength behind the text so it stays readable; running prose holds a 38em measure.
- Controls and panels are rounded; content stays unboxed. Avoid shadows heavier than the `--us-shadow-*` tokens, and manual `dark:` color branches.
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

<!--VITE PLUS START-->

# Using Vite+, the Unified Toolchain for the Web

This project is using Vite+, a unified toolchain built on top of Vite, Rolldown, Vitest, tsdown, Oxlint, Oxfmt, and Vite Task. Vite+ wraps runtime management, package management, and frontend tooling in a single global CLI called `vp`. Vite+ is distinct from Vite, and it invokes Vite through `vp dev` and `vp build`. Run `vp help` to print a list of commands and `vp <command> --help` for information about a specific command.

Docs are local at `node_modules/vite-plus/docs` or online at https://viteplus.dev/guide/.

## Built-in Commands vs Scripts

`vp <name>` runs a built-in command. `vp run <name>` runs a `package.json` script or a `vite.config.ts` task. Scripts cannot overwrite built-ins, so `vp dev` and `vp run dev` may do different things. Check `package.json` and `vite.config.ts` first, and run `vp run <name>` when the project defines a script or task with that name.

## Imports

Import `defineConfig` from `vite-plus` in `vite.config.ts`. Import test APIs (`describe`, `it`/`test`, `expect`, `vi`, hooks) from `vite-plus/test`, not from `vitest` or `@jest/globals`. A single `vite-plus` install provides them; `vp test` resolves its bundled Vitest 5 even if `vitest` is not in `package.json`, so run `tsc` and `vp lint` to catch leftover `vitest` imports that npm hoisting masks.

- Keep test configuration in the `test` block of `vite.config.ts` and remove `vitest.config.*` — Vitest loads `vitest.config.*` before `vite.config.ts` and ignores `test` settings in `vite.config.ts` while it exists.
- Custom matchers (`expect.extend`): declare methods directly on `interface Matchers<R extends void | Promise<void> = void | Promise<void>, T = unknown>` inside `declare module 'vite-plus/test'` with `import 'vite-plus/test'`. Keeping `declare module 'vitest'` requires a direct `vitest` dependency pinned to Vite+'s exact bundled version. Return `R` for synchronous matchers and `Promise<void>` for asynchronous matchers. Avoid legacy `Assertion<T>` declarations that return the received type, `unknown` or `any`. Keep generic defaults identical or `tsc` reports `TS2428`.
- Register jest-dom matchers with `import '@testing-library/jest-dom/vitest'` in a file listed in `test.setupFiles` or in each test file that uses them. The root entry targets Jest. For type checking, include the TypeScript setup file in `tsconfig.json` or add `@testing-library/jest-dom/vitest` to `compilerOptions.types`. The `types` entry loads declarations only. With jest-dom `<8` or `TS2428`/`TS2320` in `node_modules` `.d.ts` files, set `skipLibCheck: true` and verify matcher types in `.ts` files with `@ts-expect-error` probes. For global test types without a direct `vitest` dependency, use `"vite-plus/test/globals"` in `tsconfig.json` `types` instead of `"vitest/globals"`.
- Migrating from Jest? Follow `node_modules/vite-plus/docs/guide/migrate-jest.md`: `vp migrate` does not convert Jest tests or config. Move `jest.config.*` into `test` in `vite.config.ts` (merge `setupFiles` + `setupFilesAfterEnv` into `test.setupFiles`), convert `jest.*` to `vi` from `vite-plus/test`, rewrite `moduleNameMapper` aliases/extension regexes (anchor with `^.*` and absolute paths), remove `'jest'` from `tsconfig` `types`, and uninstall `jest`, `ts-jest`/`babel-jest`, `@types/jest`, and `jest-environment-*`.

## Running Scripts

Run TypeScript and JavaScript files with `vpx <file>`, for example `vpx ./scripts/seed.ts --dry-run`. It handles enums, decorators, JSX, and tsconfig `paths`, so do not add `tsx` or `ts-node` to run scripts. `vpx --watch <file>` reruns the file when a file it uses changes, in place of `tsx watch`. `vp node <file>` runs plain Node.js.

## Tool Versions

Run `vp toolchain` to show versions and relationships in the active Vite+
release. Add a tool name to select part of the graph. For example, run
`vp toolchain vite`. Use `--global` to ignore the local `vite-plus` package. Use
`vp why <package>` to show the package-manager dependency graph.

## Review Checklist

- [ ] Run `vp install` after pulling remote changes and before getting started.
- [ ] Run `vp check` and `vp test` to format, lint, type check and test changes.
- [ ] Check if there are `vite.config.ts` tasks or `package.json` scripts necessary for validation, run via `vp run <script>`.
- [ ] If setup, runtime, or package-manager behavior looks wrong, run `vp env doctor` and include its output when asking for help.

<!--VITE PLUS END-->
