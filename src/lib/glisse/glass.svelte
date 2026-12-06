<script lang="ts">
  // Svelte port of Glisse's <Glass> (MIT, Kelvin Zhang): a surface that bends, frosts and lights what's
  // behind it, in the shape its border radius gives it. The optics in ./internal are upstream's, unchanged
  // but for the two React hooks, now refract() and press(). Its stylesheet, glass.css, is imported
  // once by src/styles/global.css.
  import type { Snippet } from "svelte";
  import type { HTMLAttributes } from "svelte/elements";
  import { press } from "./internal/press";
  import { glassLens } from "./lens.svelte";

  interface Props extends HTMLAttributes<HTMLDivElement> {
    /** `regular` frosts what's behind it; `clear` lets it through, bent at the rim. Unset: Glisse's control glass. */
    variant?: "regular" | "clear";
    /** Lights up under the pointer, grows, and flexes after a drag, as a control's glass does. */
    interactive?: boolean;
    /** A colour that tints the glass. */
    tint?: string;
    children?: Snippet;
  }

  let { variant, interactive = false, tint, class: className, children, ...rest }: Props = $props();
</script>

<div
  {...rest}
  class={["lg-glass", className]}
  data-variant={variant}
  data-interactive={interactive ? "" : undefined}
  data-tint={tint ? "" : undefined}
  style:--lg-tint={tint}
  {@attach glassLens(() => [variant, tint, className, rest.style])}
  {@attach interactive ? press : undefined}
>
  {@render children?.()}
</div>
