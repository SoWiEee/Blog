<script lang="ts">
  import { onMount } from "svelte";
  import { flip } from "svelte/animate";
  import { prefersReducedMotion } from "svelte/motion";
  import {
    SegmentedControl,
    SegmentedControlIndicator,
    SegmentedControlItem,
  } from "@ui-sdk/svelte/segmented-control";
  import type { WorkField, WorkSummary } from "$lib/types";

  interface Props {
    works: WorkSummary[];
  }

  type Filter = "all" | WorkField;

  const filters: { value: Filter; label: string }[] = [
    { value: "all", label: "全部" },
    { value: "security", label: "資安" },
    { value: "ai", label: "AI" },
    { value: "systems", label: "系統" },
  ];

  let { works }: Props = $props();
  let filter = $state<Filter | null>("all");
  // Every work is in the page already; the filter only shows once it can do something.
  let mounted = $state(false);
  let shown = $derived(
    works.filter((work) => filter === "all" || filter === null || work.fields.includes(filter)),
  );

  onMount(() => {
    mounted = true;
  });
</script>

<div class="heading">
  <h2 id="works-title">作品與研究</h2>
  {#if mounted}
    <SegmentedControl
      class="us-segmented"
      data-labels
      aria-label="依領域篩選作品"
      bind:value={filter}
    >
      <SegmentedControlIndicator />
      {#each filters as item (item.value)}
        <SegmentedControlItem value={item.value}>{item.label}</SegmentedControlItem>
      {/each}
    </SegmentedControl>
    <p class="sr-only" role="status">{filter === "all" ? "" : `顯示 ${shown.length} 件作品`}</p>
  {/if}
</div>

<ul class="work-grid" role="list">
  {#each shown as work (work.id)}
    <li
      class={{ "work-featured": work.featured }}
      animate:flip={{ duration: prefersReducedMotion.current ? 0 : 300 }}
    >
      {#if work.featured}
        <article class="featured us-surface">
          {@render picture(work)}
          <div class="featured-text">
            {@render type(work)}
            <h3>
              <a href={work.url}>
                {#each work.titleWords as word, index (index)}
                  {#if index > 0}<wbr />{/if}{word}
                {/each}
              </a>
            </h3>
            <p>{work.featured.outcome}</p>
            <ul class="featured-links" role="list">
              {#each work.featured.links as link (link.href)}
                <li>
                  <a class="us-button" href={link.href}>
                    <span class="icon" aria-hidden="true">{@html link.icon}</span>
                    {link.label}
                  </a>
                </li>
              {/each}
            </ul>
          </div>
        </article>
      {:else}
        <a class="work-tile us-surface" href={work.url}>
          {@render picture(work)}
          <span class="work-tile-title">{work.title}</span>
          {@render type(work)}
        </a>
      {/if}
    </li>
  {/each}
</ul>

{#snippet picture(work: WorkSummary)}
  <span class="work-preview">
    <img {...work.image} alt="" loading="lazy" decoding="async" />
  </span>
{/snippet}

{#snippet type(work: WorkSummary)}
  <span class="work-type" lang="en">
    <!-- Icons are this repository's own build-time SVG (src/lib/icons.ts). -->
    <span class="icon" aria-hidden="true">{@html work.icon}</span>
    {work.type}
  </span>
{/snippet}

<style>
  .heading {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 0.75rem 1rem;
    min-block-size: 2.5rem;
    margin-block-end: 1.25rem;
  }

  .heading h2 {
    margin: 0;
    font-family: var(--font-editorial);
    font-size: 1.75rem;
    font-weight: 700;
    letter-spacing: -0.015em;
    line-height: 1.25;
  }

  /* A contact sheet: picture, title and field, the write-up a click away. The first work leads at four
     times the size, and with six others the five columns come out even. */
  .work-grid,
  .featured-links {
    margin: 0;
    padding: 0;
    list-style: none;
  }

  .work-grid {
    display: grid;
    gap: 0.75rem;
  }

  .work-grid > li {
    display: grid;
    min-inline-size: 0;
  }

  .work-tile,
  .featured {
    display: grid;
    padding: 0.5rem;
    border-radius: 20px;
  }

  .work-tile {
    grid-template-columns: 7rem minmax(0, 1fr);
    grid-template-rows: 1fr auto auto 1fr;
    column-gap: 0.5rem;
    color: var(--foreground);
    text-decoration: none;
    cursor: pointer;
  }

  .work-tile:focus-visible {
    outline: 2px solid var(--ring);
    outline-offset: 2px;
  }

  .work-preview {
    display: block;
    overflow: hidden;
    aspect-ratio: 16 / 11;
    border-radius: 12px;
    background: var(--background);
  }

  .work-tile .work-preview {
    grid-row: 1 / -1;
    align-self: center;
  }

  .work-preview img {
    display: block;
    inline-size: 100%;
    block-size: 100%;
    object-fit: contain;
  }

  .work-tile-title {
    grid-row: 2;
    padding-inline: 0.25rem;
    font-family: var(--font-iansui);
    font-size: 1.125rem;
    line-height: 1.45;
    overflow-wrap: anywhere;
  }

  .work-type {
    display: flex;
    gap: 0.375rem;
    color: var(--muted-foreground);
    font-size: var(--text-meta);
  }

  .work-tile .work-type {
    grid-row: 3;
    padding-inline: 0.25rem;
  }

  .work-type .icon {
    margin-block-start: 0.125rem;
  }

  .featured {
    position: relative;
  }

  .featured-text {
    padding: 0.75rem 0.5rem 0.5rem;
  }

  .featured h3 {
    margin-block: 0.25rem 0.5rem;
    font-family: var(--font-iansui);
    font-size: 1.75rem;
    font-weight: 400;
    line-height: 1.3;
    word-break: keep-all;
    text-wrap: balance;
  }

  /* The title's link covers the card; the buttons sit above it. */
  .featured h3 a::after {
    position: absolute;
    inset: 0;
    border-radius: 20px;
    content: "";
  }

  .featured-text > p {
    margin: 0;
    font-size: var(--text-ui);
    line-height: 1.7;
  }

  .featured-links {
    position: relative;
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    inline-size: fit-content;
    margin-block-start: 1rem;
  }

  @media (hover: hover) and (pointer: fine) {
    .work-tile:hover {
      color: var(--foreground);
    }

    .work-tile:hover .work-tile-title {
      color: var(--primary);
    }
  }

  @media (min-width: 40rem) {
    .work-grid {
      grid-template-columns: repeat(3, minmax(0, 1fr));
    }

    .work-featured {
      grid-column: 1 / -1;
    }

    .featured {
      grid-template-columns: minmax(0, 1.15fr) minmax(0, 1fr);
      column-gap: 1rem;
      align-items: center;
    }

    .work-tile {
      grid-template-columns: minmax(0, 1fr);
      grid-template-rows: auto 1fr auto;
      row-gap: 0.25rem;
      padding-block-end: 0.75rem;
    }

    .work-tile .work-preview {
      grid-row: 1;
      align-self: start;
      margin-block-end: 0.25rem;
    }
  }

  @media (min-width: 72rem) {
    .work-grid {
      grid-template-columns: repeat(5, minmax(0, 1fr));
    }

    .work-featured {
      grid-column: span 2;
      grid-row: span 2;
    }

    .featured {
      grid-template-rows: 1fr auto;
      grid-template-columns: minmax(0, 1fr);
      align-items: stretch;
    }

    .featured .work-preview {
      aspect-ratio: auto;
      min-block-size: 15rem;
    }
  }
</style>
