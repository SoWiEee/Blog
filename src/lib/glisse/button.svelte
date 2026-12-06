<script lang="ts">
  // Svelte port of Glisse's <Button> (MIT, Kelvin Zhang): a capsule of glass that answers a press.
  // Not ported: `loading` (its spinner and the width morph that goes with it); the site has no busy buttons.
  import type { Snippet } from "svelte";
  import type { HTMLButtonAttributes } from "svelte/elements";
  import { press } from "./internal/press";
  import { glassLens } from "./lens.svelte";

  interface Props extends HTMLButtonAttributes {
    /** Shown before the label. On its own, the button is a circle: give it an `aria-label`. */
    icon?: Snippet;
    /** `glass` is clear; `filled` fills it with the accent colour, for the primary action. */
    variant?: "glass" | "filled";
    /** An action that deletes or can't be undone: red glass, white label. */
    destructive?: boolean;
    /** Any CSS colour: a glass button's label, a filled button's fill, a destructive button's glass. */
    tint?: string;
    /** Its height: `sm` 28, `md` 32 or `lg` 40 px. */
    size?: "sm" | "md" | "lg";
    children?: Snippet;
    ref?: HTMLButtonElement | null;
  }

  let {
    icon,
    variant = "glass",
    destructive = false,
    tint,
    size,
    class: className,
    type = "button",
    children,
    ref = $bindable(null),
    ...rest
  }: Props = $props();
</script>

<button
  bind:this={ref}
  {...rest}
  {type}
  class={["lg-glass lg-button", className]}
  data-icon={icon ? (children ? "" : "only") : undefined}
  data-variant={variant === "glass" ? undefined : variant}
  data-destructive={destructive ? "" : undefined}
  data-tint={tint ? "" : undefined}
  data-size={size}
  style:--lg-tint={tint}
  {@attach press}
  {@attach glassLens(() => [variant, tint, size, className])}
>
  {@render icon?.()}
  {@render children?.()}
</button>
