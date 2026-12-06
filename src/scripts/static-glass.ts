import { startGlass } from "@/lib/glisse/static";

// Static markup marked `data-glass` (tags, the footer, panels) gets its liquid glass once the page has
// painted; `data-glass="press"` also answers a press, as a control does.
for (const element of document.querySelectorAll<HTMLElement>("[data-glass]")) {
  startGlass(element, { press: element.dataset.glass === "press" });
}
