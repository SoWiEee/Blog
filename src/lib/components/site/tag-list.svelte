<script lang="ts">
  import type { PostSummary } from "$lib/types";
  import { cn } from "$lib/utils";

  interface Props {
    tags: PostSummary["tags"];
    class?: string;
    label?: string;
  }

  let { tags, class: className, label = "Tags" }: Props = $props();
</script>

<ul class={cn("m-0 flex list-none flex-wrap gap-2 p-0", className)} aria-label={label}>
  {#each tags as tag (tag.url)}
    <li><a class="us-badge" href={tag.url}>{tag.name}</a></li>
  {/each}
</ul>
