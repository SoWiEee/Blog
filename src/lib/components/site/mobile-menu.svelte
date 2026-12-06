<script lang="ts">
  import Menu from "@icons/lucide/menu";
  import X from "@icons/lucide/x";
  import { Button as GlassButton } from "$lib/glisse";
  import { glassOn } from "$lib/glisse/lens.svelte";
  import * as Dialog from "$lib/components/ui/dialog";
  import { cn } from "$lib/utils.js";

  interface PageLink {
    name: "home" | "about" | "portfolio" | "blog" | "archive" | "tags";
    label: "Home" | "About" | "Portfolio" | "Blogs" | "Archive" | "Search";
    url: string;
    current: boolean;
  }

  interface Props {
    pages: PageLink[];
  }

  let { pages }: Props = $props();
  let open = $state(false);
  // The drawer is Glisse glass: a regular pane inset from the window's edge.
  let panel = $state<HTMLElement | null>(null);
  glassOn(() => panel);
</script>

<Dialog.Root bind:open>
  <Dialog.Trigger>
    {#snippet child({ props })}
      <GlassButton
        {...props}
        size="md"
        class="lg:hidden"
        aria-label={open ? "Close menu" : "Open menu"}
        id="site-menu"
      >
        {#snippet icon()}
        <span class="relative size-[16px]" aria-hidden="true">
          <Menu
            class={cn(
              "absolute inset-0 size-full transition-[opacity,rotate,scale] duration-200 ease-out",
              open ? "rotate-90 scale-75 opacity-0" : "rotate-0 scale-100 opacity-100",
            )}
            strokeWidth={1.5}
          />
          <X
            class={cn(
              "absolute inset-0 size-full transition-[opacity,rotate,scale] duration-200 ease-out",
              open ? "rotate-0 scale-100 opacity-100" : "-rotate-90 scale-75 opacity-0",
            )}
            strokeWidth={1.5}
          />
        </span>
        {/snippet}
      </GlassButton>
    {/snippet}
  </Dialog.Trigger>

  <Dialog.Content
    bind:ref={panel}
    data-variant="regular"
    showCloseButton={false}
    class="lg-glass top-2 left-2 right-auto flex h-[calc(100dvh-1rem)] w-[calc(100%-1rem)] max-w-xs translate-x-0 translate-y-0 flex-col gap-0 rounded-[28px] border-0 bg-(--lg-glass) p-0 ring-0 duration-200 data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=open]:fade-in-0 data-[state=closed]:fade-out-0 data-[state=open]:slide-in-from-left data-[state=closed]:slide-out-to-left"
  >
    <Dialog.Header class="gap-1.5 px-4 pt-5 pb-2">
      <Dialog.Title class="px-3 text-[13px] leading-normal font-normal text-muted-foreground">Menu</Dialog.Title>
      <Dialog.Description class="sr-only">Primary navigation</Dialog.Description>
    </Dialog.Header>

    <nav aria-label="Menu" class="site-menu-nav flex-1 overflow-y-auto px-4 py-2">
      <ul class="m-0 flex list-none flex-col gap-0.5 p-0">
        {#each pages as page (page.url)}
          <li>
            <a
              class={cn(
                "flex min-h-11 items-center rounded-full px-3 text-base no-underline hover:bg-(--lg-hover) hover:text-foreground",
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

    <Dialog.Close>
      {#snippet child({ props })}
        <GlassButton {...props} size="sm" class="absolute top-3 right-3" aria-label="Close">
          {#snippet icon()}
            <X class="size-[16px]" strokeWidth={1.5} aria-hidden="true" />
          {/snippet}
        </GlassButton>
      {/snippet}
    </Dialog.Close>
  </Dialog.Content>
</Dialog.Root>
