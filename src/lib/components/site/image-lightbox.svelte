<script lang="ts">
  import { onMount, tick } from "svelte";
  import { innerHeight, innerWidth } from "svelte/reactivity/window";
  import X from "@icons/keyline-icons/x";
  import {
    Dialog,
    DialogBackdrop,
    DialogClose,
    DialogContent,
    DialogTitle,
  } from "@ui-sdk/svelte/dialog";

  // The article's own <img> elements stay in its Markdown; this only borrows them to open one.
  interface Shown {
    source: HTMLImageElement;
    trigger: HTMLButtonElement;
    alt: string;
    width: number;
    height: number;
    from: DOMRect;
  }

  let open = $state(false);
  let zoomed = $state(false);
  let shown = $state.raw<Shown | null>(null);
  let stage = $state<HTMLDivElement>();

  let viewWidth = $derived(innerWidth.current ?? 1024);
  let viewHeight = $derived(innerHeight.current ?? 768);
  // The whole picture on screen, never drawn larger than it is.
  let fitWidth = $derived(
    shown
      ? Math.min(shown.width, viewWidth - 32, ((viewHeight - 128) * shown.width) / shown.height)
      : 0,
  );
  // Full size, or twice the fitted one where that is larger, so small print reads on a phone.
  let zoomWidth = $derived(shown ? Math.max(Math.min(shown.width, 2400), fitWidth * 2) : 0);
  let width = $derived(zoomed ? zoomWidth : fitWidth);

  // Most screenshots are captioned "Source", which names nothing.
  const nameOf = (image: HTMLImageElement) => {
    const alt = image.alt.trim();
    return alt === "Source" ? "" : alt;
  };

  function show(source: HTMLImageElement, trigger: HTMLButtonElement) {
    const width = Number(source.getAttribute("width")) || source.naturalWidth;
    const height = Number(source.getAttribute("height")) || source.naturalHeight;
    if (!width || !height) return;

    shown = {
      source,
      trigger,
      alt: nameOf(source),
      width,
      height,
      from: source.getBoundingClientRect(),
    };
    zoomed = false;
    open = true;
    // The picture leaves its place in the text and comes back to it.
    source.style.opacity = "0";
  }

  function handleOpenChange(next: boolean) {
    if (next || !shown) return;
    zoomed = false;
    shown = { ...shown, from: shown.source.getBoundingClientRect() };
  }

  function handleClosed(isOpen: boolean) {
    if (!isOpen) shown?.source.style.removeProperty("opacity");
  }

  async function toggleZoom(event: MouseEvent & { currentTarget: HTMLButtonElement }) {
    const box = event.currentTarget.getBoundingClientRect();
    // A key press has no pointer position: zoom on the middle.
    const byPointer = event.detail > 0;
    const x = byPointer ? (event.clientX - box.left) / box.width : 0.5;
    const y = byPointer ? (event.clientY - box.top) / box.height : 0.5;
    const image = event.currentTarget;

    zoomed = !zoomed;
    await tick();
    if (!zoomed || !stage) return;
    stage.scrollTo({
      left: image.offsetLeft + x * image.offsetWidth - stage.clientWidth / 2,
      top: image.offsetTop + y * image.offsetHeight - stage.clientHeight / 2,
    });
  }

  onMount(() => {
    const undo: (() => void)[] = [];

    for (const image of document.querySelectorAll<HTMLImageElement>(".prose img")) {
      if (image.closest("a, button")) continue;
      const button = document.createElement("button");
      const name = nameOf(image);
      button.type = "button";
      button.className = "us-enlarge";
      button.setAttribute("aria-label", name ? `Enlarge image: ${name}` : "Enlarge image");
      button.setAttribute("aria-haspopup", "dialog");
      button.addEventListener("click", () => show(image, button));
      image.replaceWith(button);
      button.append(image);
      undo.push(() => button.replaceWith(image));
    }

    return () => undo.forEach((restore) => restore());
  });
</script>

<Dialog
  bind:open
  presentation="dialog"
  onOpenChange={handleOpenChange}
  onOpenChangeComplete={handleClosed}
>
  <DialogBackdrop class="us-backdrop us-lightbox-backdrop" />
  <DialogContent class="us-lightbox" finalFocus={() => shown?.trigger ?? null}>
    {#if shown}
      <DialogTitle class="sr-only">{shown.alt || "Image"}</DialogTitle>
      <!-- Clicking beside the picture closes it; Escape and the close button do the same by keyboard. -->
      <!-- svelte-ignore a11y_click_events_have_key_events, a11y_no_static_element_interactions -->
      <div
        bind:this={stage}
        class="us-lightbox__stage"
        onclick={(event) => {
          if (event.target !== event.currentTarget) return;
          handleOpenChange(false);
          open = false;
        }}
      >
        <button
          type="button"
          class="us-lightbox__image"
          data-zoomed={zoomed ? "" : undefined}
          aria-label={zoomed ? "Zoom out" : "Zoom in"}
          style:width={`${width}px`}
          style:aspect-ratio={`${shown.width} / ${shown.height}`}
          style:background-image={`url("${shown.source.currentSrc || shown.source.src}")`}
          style:--from-x={`${shown.from.left + shown.from.width / 2 - viewWidth / 2}px`}
          style:--from-y={`${shown.from.top + shown.from.height / 2 - viewHeight / 2}px`}
          style:--from-scale={fitWidth ? shown.from.width / fitWidth : 1}
          onclick={toggleZoom}
        >
          <img
            src={shown.source.src}
            srcset={shown.source.srcset || undefined}
            sizes={`${Math.round(width)}px`}
            alt={shown.alt}
          />
        </button>
      </div>
      {#if shown.alt && !zoomed}
        <p class="us-lightbox__caption" aria-hidden="true">{shown.alt}</p>
      {/if}
      <DialogClose class="us-button us-lightbox__close" data-icon="only" aria-label="Close image">
        <X class="size-4" aria-hidden="true" />
      </DialogClose>
    {/if}
  </DialogContent>
</Dialog>
