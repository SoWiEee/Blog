<script lang="ts" generics="T extends string">
  // Svelte port of Glisse's <SegmentedControl> (MIT, Kelvin Zhang): a choice between a few options, a thumb
  // on a track that, held or dragged, lifts into a lens over the labels. The engine, attach() in
  // ./internal/segments, is upstream's; this file stands in for its React component, Segments.
  import type { Snippet } from "svelte";
  import type { HTMLAttributes } from "svelte/elements";
  import { refract } from "./internal/refraction";
  import { attach, SEGMENT_LENS, type Controller } from "./internal/segments";

  interface Item {
    value: T;
    /** The segment's text, or its accessible name when `content` draws it. */
    label: string;
  }

  interface Props extends Omit<HTMLAttributes<HTMLDivElement>, "children"> {
    items: Item[];
    /** The selected segment's `value`, or `null` for none. */
    value?: T | null;
    /** Called with the new value and the segment chosen, after `value` changes. */
    onValueChange?: (value: T, segment: HTMLElement) => void;
    /** Its height: `sm` 28, `md` 32 or `lg` 40 px. */
    size?: "sm" | "md" | "lg";
    /** Draws a segment in place of its label, such as an icon. */
    content?: Snippet<[Item]>;
  }

  let {
    items,
    value = $bindable(null),
    onValueChange,
    size,
    content,
    class: className,
    style,
    ...rest
  }: Props = $props();

  let bar = $state<HTMLDivElement>();
  let glass = $state<HTMLSpanElement>();
  let thumb = $state<HTMLSpanElement>();
  let labels = $state<HTMLSpanElement>();
  let lensed = $state<HTMLSpanElement>();
  let lens = $state<HTMLSpanElement>();
  let tint = $state<HTMLSpanElement>();
  let row = $state<HTMLSpanElement>();

  const selected = $derived(items.findIndex((item) => item.value === value));
  const signature = $derived(items.map((item) => item.value).join("\n"));
  let controller: Controller | null = null;

  function refraction(selection: boolean) {
    return (element: HTMLElement) => refract(element, selection).stop;
  }

  $effect(() => {
    void signature;
    if (!bar || !glass || !thumb || !labels || !lensed || !lens || !tint || !row) return;
    const instance = attach(
      { bar, glass, thumb, labels, lensed, lens, tint, row },
      SEGMENT_LENS,
      false,
      (index) => {
        const item = items[index];
        if (!item) return;
        value = item.value;
        onValueChange?.(item.value, labels!.querySelectorAll<HTMLElement>(".lg-tab")[index]);
      },
    );
    controller = instance;
    return () => {
      instance.destroy();
      controller = null;
    };
  });

  $effect(() => {
    void signature;
    controller?.setActive(selected);
  });
</script>

{#snippet face(item: Item)}
  {#if content}{@render content(item)}{:else}<span class="lg-tab-text">{item.label}</span>{/if}
{/snippet}

<div
  bind:this={bar}
  {...rest}
  role="radiogroup"
  class={["lg-segmented", className]}
  data-size={size}
  style={`--lg-index: ${Math.max(selected, 0)}; --lg-tabs: ${items.length};${style ? ` ${style}` : ""}`}
>
  <span bind:this={glass} class="lg-glass lg-tab-bar-glass" aria-hidden="true" {@attach refraction(false)}></span>
  <span bind:this={thumb} class="lg-segmented-thumb" aria-hidden="true"></span>
  <span bind:this={labels} class="lg-tab-labels" role="none">
    {#each items as item, index (item.value)}
      <button
        type="button"
        role="radio"
        class="lg-tab"
        data-selected={index === selected ? "" : undefined}
        aria-checked={index === selected}
        aria-label={content ? item.label : undefined}
        tabindex={index === selected || (selected < 0 && index === 0) ? 0 : -1}
      >
        <span class="lg-tab-face">{@render face(item)}</span>
      </button>
    {/each}
  </span>
  <span bind:this={lensed} class="lg-tab-labels lg-tab-lensed" aria-hidden="true">
    {#each items as item, index (item.value)}
      <span class="lg-tab-copy" data-selected={index === selected ? "" : undefined}>{@render face(item)}</span>
    {/each}
  </span>
  <span bind:this={tint} class="lg-tab-tint" aria-hidden="true">
    <span bind:this={row} class="lg-tab-row">
      {#each items as item (item.value)}
        <span class="lg-tab-copy">{@render face(item)}</span>
      {/each}
    </span>
  </span>
  <span bind:this={lens} class="lg-glass lg-tab-lens" aria-hidden="true" {@attach refraction(true)}>
    <span class="lg-tab-rim"></span>
  </span>
</div>
