<script lang="ts">
  import Menu from "@icons/keyline-icons/menu";
  import X from "@icons/keyline-icons/x";
  import {
    Drawer,
    DrawerBackdrop,
    DrawerClose,
    DrawerContent,
    DrawerTitle,
    DrawerTrigger,
  } from "@ui-sdk/svelte/drawer";
  import { cn } from "$lib/utils.js";

  interface PageLink {
    name: "home" | "portfolio" | "articles" | "archive" | "tags";
    label: "Home" | "Portfolio" | "Articles" | "Archive" | "Search";
    url: string;
    current: boolean;
  }

  interface Props {
    pages: PageLink[];
  }

  let { pages }: Props = $props();
  let open = $state(false);
</script>

<Drawer bind:open side="start">
  <DrawerTrigger id="site-menu" class="us-button lg:hidden" data-icon="only" aria-label="Open menu">
    <Menu class="size-[16px]" strokeWidth={1.5} aria-hidden="true" />
  </DrawerTrigger>

  <DrawerBackdrop class="us-backdrop" />
  <DrawerContent class="us-drawer">
    <DrawerTitle
      class="m-0 flex h-16 shrink-0 items-center px-7 text-[13px] leading-normal font-normal text-muted-foreground"
    >
      Menu
    </DrawerTitle>

    <nav aria-label="Menu" class="site-menu-nav flex-1 overflow-y-auto px-4 py-1">
      <ul class="m-0 flex list-none flex-col gap-0.5 p-0">
        {#each pages as page (page.url)}
          <li>
            <a
              class={cn(
                "flex min-h-11 items-center rounded-full px-3 text-base no-underline hover:bg-muted hover:text-foreground",
                page.current ? "text-foreground" : "text-muted-foreground",
              )}
              href={page.url}
              aria-current={page.current ? "page" : undefined}
            >
              {page.label}
            </a>
          </li>
        {/each}
      </ul>
    </nav>

    <DrawerClose
      class="us-button absolute! top-3.5 right-3.5"
      data-icon="only"
      data-quiet=""
      aria-label="Close"
    >
      <X class="size-[16px]" strokeWidth={1.5} aria-hidden="true" />
    </DrawerClose>
  </DrawerContent>
</Drawer>
