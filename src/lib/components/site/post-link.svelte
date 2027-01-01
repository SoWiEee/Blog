<script lang="ts">
  import { HoverCard, HoverCardContent, HoverCardTrigger } from "@ui-sdk/svelte/hover-card";
  import type { PostSummary } from "$lib/types";

  interface Props {
    label: string;
    post: Pick<PostSummary, "title" | "url" | "description" | "formattedDate" | "readingTime">;
  }

  let { label, post }: Props = $props();
</script>

<HoverCard delay={350}>
  <HoverCardTrigger href={post.url}>{label}</HoverCardTrigger>
  <HoverCardContent class="us-hover-card" side="bottom" align="start" sideOffset={8}>
    <span class="us-hover-card__title">{post.title}</span>
    {#if post.description}
      <span class="us-hover-card__text">{post.description}</span>
    {/if}
    <span class="us-hover-card__meta" lang="en">{post.formattedDate} · {post.readingTime}</span>
  </HoverCardContent>
</HoverCard>
