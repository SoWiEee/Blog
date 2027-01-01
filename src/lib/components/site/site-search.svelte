<script lang="ts">
  import { onMount, tick } from "svelte";
  import Search from "@icons/keyline-icons/search";
  import SearchX from "@icons/keyline-icons/search-x";
  import { Button } from "@ui-sdk/svelte/button";
  import {
    Command,
    CommandEmpty,
    CommandGroup,
    CommandGroupLabel,
    CommandInput,
    CommandItem,
    CommandList,
  } from "@ui-sdk/svelte/command";
  import { Dialog, DialogBackdrop, DialogContent, DialogTitle } from "@ui-sdk/svelte/dialog";
  import type { PostSummary } from "$lib/types";

  interface PageLink {
    name: "home" | "portfolio" | "articles" | "archive" | "tags";
    url: string;
  }

  interface Props {
    pages: PageLink[];
    posts: PostSummary[];
  }

  const pageLabels = {
    home: "Home",
    portfolio: "Portfolio",
    articles: "Articles",
    archive: "Archive",
    tags: "Search",
  };
  const pageDescriptions = {
    home: "Featured and recent posts",
    portfolio: "About me, projects and research",
    articles: "All blog posts",
    archive: "Posts by year",
    tags: "Search posts and filter by tag",
  };

  let { pages, posts }: Props = $props();
  let open = $state(false);
  let shortcut = $state("Ctrl K");
  let query = $state("");
  // Undefined until the palette highlights its first row itself.
  let selectedValue = $state<string | null>();
  let words = $derived(query.toLocaleLowerCase().split(/\s+/).filter(Boolean));
  let searching = $derived(words.length > 0);
  let filteredPages = $derived.by(() => {
    if (!searching) return pages;
    return pages.filter((page) => {
      const haystack = `${page.name} ${pageDescriptions[page.name]}`.toLocaleLowerCase();
      return words.every((word) => haystack.includes(word));
    });
  });
  let filteredPosts = $derived.by(() => {
    if (!searching) return posts.slice(0, 5);
    return posts.filter((post) => {
      const haystack = `${post.title} ${post.description ?? ""}`.toLocaleLowerCase();
      return words.every((word) => haystack.includes(word));
    });
  });
  let activeLabel = $derived.by(() => {
    const firstPage = filteredPages[0];
    const firstPost = filteredPosts[0];
    const active =
      selectedValue ?? (firstPage ? `page:${firstPage.url}` : firstPost && `post:${firstPost.url}`);
    const page = pages.find((item) => active === `page:${item.url}`);
    if (page) return pageLabels[page.name];
    const post = posts.find((item) => active === `post:${item.url}`);
    return post?.title ?? "";
  });

  function openSearch() {
    query = "";
    selectedValue = undefined;
    open = true;
  }

  // Each row is a real link, so a click follows it by itself; Enter in the field has no link to follow.
  function follow(event: Event, url: string) {
    if (!(event instanceof MouseEvent)) window.location.assign(url);
    else if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    open = false;
  }

  function handleKeydown(event: KeyboardEvent) {
    if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === "k") {
      event.preventDefault();
      if (open) {
        open = false;
      } else {
        openSearch();
      }
    }
  }

  onMount(() => {
    if (/Mac|iPhone|iPad/.test(navigator.platform)) shortcut = "⌘K";
    let returningFromSearch = false;

    try {
      returningFromSearch = sessionStorage.getItem("search-portal-return") === "1";
      if (returningFromSearch) {
        sessionStorage.removeItem("search-portal-return");
      }
    } catch {}

    const onSearchPage = Boolean(document.getElementById("tags-page-search-bar"));
    document.documentElement.removeAttribute("data-search-portal-return");

    if (!returningFromSearch || onSearchPage) return;

    void tick().then(() => {
      const source = [
        document.getElementById("site-search"),
        document.getElementById("site-search-mobile"),
      ].find((element) => element && element.getBoundingClientRect().width > 0);
      if (!source) return;

      const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      source.style.transformOrigin = "right center";
      const animation = source.animate(
        reducedMotion
          ? [{ opacity: 0 }, { opacity: 1 }]
          : [
              { opacity: 0, transform: "scaleX(0)" },
              { opacity: 1, transform: "scaleX(1)" },
            ],
        {
          duration: reducedMotion ? 150 : 350,
          easing: reducedMotion ? "ease" : "cubic-bezier(0.22, 1, 0.36, 1)",
          fill: "both",
        },
      );
      void animation.finished.then(
        () => animation.cancel(),
        () => {},
      );
    });
  });
</script>

<svelte:window onkeydown={handleKeydown} />

<Button
  id="site-search"
  data-size="sm"
  class="us-button hidden pr-1.5 text-muted-foreground md:inline-flex"
  aria-label="Search pages and posts"
  aria-keyshortcuts="Meta+K Control+K"
  onclick={openSearch}
>
  <Search class="size-[16px]" strokeWidth={1.5} aria-hidden="true" />
  <span>Search</span>
  <kbd
    class="rounded-full border-0 bg-muted px-1.5 py-px font-mono text-[11px] font-medium leading-normal"
  >
    {shortcut}
  </kbd>
</Button>
<Button
  id="site-search-mobile"
  data-icon="only"
  class="us-button md:hidden"
  aria-label="Search pages and posts"
  aria-keyshortcuts="Meta+K Control+K"
  onclick={openSearch}
>
  <Search class="size-[16px]" strokeWidth={1.5} aria-hidden="true" />
</Button>

<Dialog bind:open presentation="dialog">
  <DialogBackdrop class="us-backdrop" />
  <DialogContent class="us-palette">
    <DialogTitle class="sr-only">Search</DialogTitle>
    <Command bind:query bind:value={selectedValue} filter={false} loop announcement={() => null}>
      <div class="us-palette__field">
        <Search class="size-4 shrink-0" strokeWidth={1.5} aria-hidden="true" />
        <CommandInput
          aria-label="Search pages and posts"
          placeholder="Search"
          autocomplete="off"
          spellcheck="false"
        />
      </div>
      <p class="sr-only" role="status" aria-live="polite" aria-atomic="true">
        {searching ? `${filteredPages.length + filteredPosts.length} results` : ""}
      </p>
      <CommandList aria-label="Results">
        <CommandEmpty>
          <div class="us-empty">
            <span class="us-empty__media" aria-hidden="true"><SearchX /></span>
            <p class="us-empty__title">No matches</p>
            <p>Try fewer or different words.</p>
          </div>
        </CommandEmpty>
        {#if filteredPages.length > 0}
          <CommandGroup>
            <CommandGroupLabel>Go to</CommandGroupLabel>
            {#each filteredPages as page (page.url)}
              {@render row(
                `page:${page.url}`,
                page.url,
                pageLabels[page.name],
                pageDescriptions[page.name],
                false,
              )}
            {/each}
          </CommandGroup>
        {/if}
        {#if filteredPosts.length > 0}
          <CommandGroup>
            <CommandGroupLabel>{searching ? "Posts" : "Recent posts"}</CommandGroupLabel>
            {#each filteredPosts as post (post.url)}
              {@render row(`post:${post.url}`, post.url, post.title, post.formattedDate, true)}
            {/each}
          </CommandGroup>
        {/if}
      </CommandList>
      {#if searching && filteredPages.length + filteredPosts.length === 0}
        <Button
          class="us-button mx-auto mb-6"
          data-size="sm"
          onclick={(event) => {
            query = "";
            (event.currentTarget as HTMLElement)
              .closest('[data-slot="command"]')
              ?.querySelector("input")
              ?.focus();
          }}
        >
          Clear search
        </Button>
      {/if}
      <div
        class="flex h-9 shrink-0 items-center gap-4 overflow-hidden border-t border-border px-4 text-xs text-muted-foreground"
      >
        <span class="flex shrink-0 items-center gap-1.5">
          Select {@render keyCap("↑")}{@render keyCap("↓")}
        </span>
        <span class="flex shrink-0 items-center gap-1.5">Close {@render keyCap("Esc")}</span>
        {#if activeLabel}
          <span class="ml-auto flex min-w-0 items-center gap-1.5 text-foreground">
            <span class="truncate">Go to {activeLabel}</span>
            {@render keyCap("↵")}
          </span>
        {/if}
      </div>
    </Command>
  </DialogContent>
</Dialog>

{#snippet row(
  value: string,
  url: string,
  label: string,
  detail: string | undefined,
  titled: boolean,
)}
  <CommandItem {value} {label} onSelect={(event) => follow(event, url)}>
    {#snippet render({ props })}
      <a {...props} href={url}>
        <span class={titled ? "min-w-0 flex-1 truncate" : "shrink-0 truncate"}>{label}</span>
        <span
          class={
            titled ? "shrink-0 text-muted-foreground" : "min-w-0 truncate text-muted-foreground"
          }
        >
          {detail}
        </span>
      </a>
    {/snippet}
  </CommandItem>
{/snippet}

{#snippet keyCap(label: string)}
  <kbd
    class="flex h-5 min-w-5 shrink-0 items-center justify-center rounded-[5px] bg-muted px-1 font-mono text-[10px] font-normal"
  >
    {label}
  </kbd>
{/snippet}
