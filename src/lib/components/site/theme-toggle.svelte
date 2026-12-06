<script lang="ts">
  import { onMount, tick } from "svelte";
  import Monitor from "@icons/lucide/monitor";
  import Moon from "@icons/lucide/moon";
  import Sun from "@icons/lucide/sun";
  import SegmentedControl from "$lib/glisse/segmented-control.svelte";

  type Theme = "light" | "dark" | "system";

  const themes: { value: Theme; label: string }[] = [
    { value: "light", label: "Light theme" },
    { value: "dark", label: "Dark theme" },
    { value: "system", label: "System theme" },
  ];

  // Null until mounted, so the control shows no selection it can't yet know.
  let theme = $state<Theme | null>(null);
  let transitionRunning = false;
  let headerClonePopover: HTMLElement | null = null;

  function applyTheme(selectedTheme: Theme) {
    if (selectedTheme === "system") {
      document.documentElement.removeAttribute("data-theme");
    } else {
      document.documentElement.setAttribute("data-theme", selectedTheme);
    }

    try {
      localStorage.setItem("theme", selectedTheme);
    } catch {
      // The selected theme still applies when storage is unavailable.
    }

    theme = selectedTheme;
  }

  function removeHeaderClone() {
    headerClonePopover?.remove();
    headerClonePopover = null;
  }

  // View Transitions flatten backdrop-filter; keep a live glass header above them.
  function cloneFloatingHeader() {
    if (headerClonePopover) return;
    if (!window.matchMedia("(min-width: 64rem)").matches) return;

    const header = document.querySelector<HTMLElement>("[data-site-header]");
    if (!header?.hasAttribute("data-scrolled")) return;

    const rect = header.getBoundingClientRect();
    const clone = header.cloneNode(true) as HTMLElement;
    clone.querySelectorAll("script").forEach((script) => script.remove());
    clone.querySelectorAll("[id]").forEach((element) => {
      if (element.id !== "theme-toggle") element.removeAttribute("id");
    });
    clone.removeAttribute("data-site-header");
    clone.style.setProperty("view-transition-name", "none", "important");
    clone.setAttribute("aria-hidden", "true");
    clone.setAttribute("inert", "");

    const popover = document.createElement("div");
    popover.className = "header-clone-popover";
    popover.setAttribute("popover", "manual");
    popover.setAttribute("aria-hidden", "true");
    popover.setAttribute("inert", "");
    popover.style.top = `${rect.top}px`;
    popover.style.left = `${rect.left}px`;
    popover.style.width = `${rect.width}px`;
    popover.style.height = `${rect.height}px`;
    popover.append(clone);
    document.body.append(popover);

    const popoverElement = popover as HTMLElement & {
      showPopover?: () => void;
    };
    if (typeof popoverElement.showPopover !== "function") {
      popover.remove();
      return;
    }

    try {
      popoverElement.showPopover();
    } catch {
      popover.remove();
      return;
    }

    headerClonePopover = popover;
  }

  function finishThemeTransition() {
    removeHeaderClone();
    const root = document.documentElement;
    root.removeAttribute("data-theme-switching");
    root.style.removeProperty("--theme-transition-x");
    root.style.removeProperty("--theme-transition-y");
    root.style.removeProperty("--theme-transition-radius");
    transitionRunning = false;
  }

  function resolved(selectedTheme: Theme) {
    if (selectedTheme !== "system") return selectedTheme;
    return window.matchMedia("(prefers-color-scheme: dark)").matches
      ? "dark"
      : "light";
  }

  function changeTheme(selectedTheme: Theme, segment: HTMLElement) {
    const root = document.documentElement;
    // The same colours either way (system resolving to the current theme): no circle to draw.
    if (transitionRunning || resolved(selectedTheme) === resolved(previous)) {
      applyTheme(selectedTheme);
      previous = selectedTheme;
      return;
    }
    previous = selectedTheme;
    const reducedMotion = window.matchMedia(
      "(prefers-reduced-motion: reduce)",
    ).matches;

    if (!document.startViewTransition || reducedMotion) {
      root.setAttribute("data-theme-switching", "");
      applyTheme(selectedTheme);
      void root.offsetWidth;
      requestAnimationFrame(finishThemeTransition);
      return;
    }

    const rect = segment.getBoundingClientRect();
    const x = rect.left + rect.width / 2;
    const y = rect.top + rect.height / 2;
    const radius = Math.hypot(
      Math.max(x, window.innerWidth - x),
      Math.max(y, window.innerHeight - y),
    );

    root.style.setProperty("--theme-transition-x", `${x}px`);
    root.style.setProperty("--theme-transition-y", `${y}px`);
    root.style.setProperty("--theme-transition-radius", `${radius}px`);
    root.setAttribute("data-theme-switching", "");
    transitionRunning = true;
    cloneFloatingHeader();

    let transition: ViewTransition;
    try {
      transition = document.startViewTransition(async () => {
        applyTheme(selectedTheme);
        await tick();
      });
    } catch (error) {
      removeHeaderClone();
      transitionRunning = false;
      throw error;
    }

    void transition.finished.then(
      finishThemeTransition,
      finishThemeTransition,
    );
  }

  // The theme in effect before a change: the control's value has already moved on by then.
  let previous: Theme = "system";

  onMount(() => {
    // Head.astro's bootstrap has applied the stored theme; read back what it chose.
    const explicitTheme = document.documentElement.dataset.theme;
    theme = previous =
      explicitTheme === "light" || explicitTheme === "dark"
        ? explicitTheme
        : "system";
  });
</script>

<SegmentedControl
  id="theme-toggle"
  aria-label="Theme"
  size="sm"
  items={themes}
  bind:value={theme}
  onValueChange={changeTheme}
>
  {#snippet content(item)}
    <span class="lg-tab-text theme-toggle__icon">
      {#if item.value === "light"}
        <Sun strokeWidth={1.5} />
      {:else if item.value === "dark"}
        <Moon strokeWidth={1.5} />
      {:else}
        <Monitor strokeWidth={1.5} />
      {/if}
    </span>
  {/snippet}
</SegmentedControl>
