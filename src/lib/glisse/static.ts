/**
 * Glass for markup that isn't a Svelte component (Astro pages, elements a script makes): the element
 * carries the `lg-glass` class and its look from glass.css at once; its lens and press load after first
 * paint, so the optics stay out of the page's first script.
 */
export function startGlass(
  element: HTMLElement,
  options: { press?: boolean } = {},
): void {
  void import("./internal/refraction").then(({ refract }) => refract(element));
  if (options.press)
    void import("./internal/press").then(({ press }) => press(element));
}
