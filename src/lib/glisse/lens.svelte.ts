import type { Attachment } from "svelte/attachments";
import { refract } from "./internal/refraction";

/**
 * Glass's lens on an element: fitted when it mounts, refitted whenever what `shape` reads changes (React's
 * Glisse refitted after every render; its maps are cached, so a refit with nothing changed is cheap).
 */
export function glassLens(shape: () => unknown): Attachment<HTMLElement> {
  return (element) => {
    const lens = refract(element);
    $effect(() => {
      shape();
      lens.refit();
    });
    return () => lens.stop();
  };
}

/**
 * Glass's lens on an element a component only hands over by `bind:ref`, such as Bits UI's dialog content
 * (Bits passes string-keyed props only, so an attachment would not reach it). Call in a component's script.
 */
export function glassOn(element: () => HTMLElement | null | undefined): void {
  $effect(() => {
    const target = element();
    if (!target) return;
    const lens = refract(target);
    return () => lens.stop();
  });
}
