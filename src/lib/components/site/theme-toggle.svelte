<script lang="ts">
  import { onMount, tick } from "svelte";
  import Monitor from "@icons/keyline-icons/monitor";
  import Moon from "@icons/keyline-icons/moon";
  import Sun from "@icons/keyline-icons/sun";
  import {
    SegmentedControl,
    SegmentedControlIndicator,
    SegmentedControlItem,
  } from "@ui-sdk/svelte/segmented-control";
  import { Tooltip, TooltipContent, TooltipTrigger } from "@ui-sdk/svelte/tooltip";

  type Theme = "light" | "dark" | "system";

  const themes: { value: Theme; label: string }[] = [
    { value: "light", label: "Light theme" },
    { value: "dark", label: "Dark theme" },
    { value: "system", label: "System theme" },
  ];

  // Null until mounted, so the control shows no selection it can't yet know.
  let theme = $state<Theme | null>(null);
  let transitionRunning = false;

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

  function finishThemeTransition() {
    const root = document.documentElement;
    root.removeAttribute("data-theme-switching");
    root.style.removeProperty("--theme-transition-x");
    root.style.removeProperty("--theme-transition-y");
    root.style.removeProperty("--theme-transition-radius");
    transitionRunning = false;
  }

  function resolved(selectedTheme: Theme) {
    if (selectedTheme !== "system") return selectedTheme;
    return window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  }

  function changeTheme(selectedTheme: Theme | null) {
    if (!selectedTheme) return;
    const root = document.documentElement;
    // The same colours either way (system resolving to the current theme): no circle to draw.
    if (transitionRunning || resolved(selectedTheme) === resolved(previous)) {
      applyTheme(selectedTheme);
      previous = selectedTheme;
      return;
    }
    previous = selectedTheme;
    const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

    if (!document.startViewTransition || reducedMotion) {
      root.setAttribute("data-theme-switching", "");
      applyTheme(selectedTheme);
      void root.offsetWidth;
      requestAnimationFrame(finishThemeTransition);
      return;
    }

    // The new theme opens as a circle from the option chosen.
    const rect = document
      .querySelector(`#theme-toggle [data-theme-option="${selectedTheme}"]`)
      ?.getBoundingClientRect();
    const x = rect ? rect.left + rect.width / 2 : window.innerWidth;
    const y = rect ? rect.top + rect.height / 2 : 0;
    const radius = Math.hypot(
      Math.max(x, window.innerWidth - x),
      Math.max(y, window.innerHeight - y),
    );

    root.style.setProperty("--theme-transition-x", `${x}px`);
    root.style.setProperty("--theme-transition-y", `${y}px`);
    root.style.setProperty("--theme-transition-radius", `${radius}px`);
    root.setAttribute("data-theme-switching", "");
    transitionRunning = true;

    let transition: ViewTransition;
    try {
      transition = document.startViewTransition(async () => {
        applyTheme(selectedTheme);
        await tick();
      });
    } catch (error) {
      transitionRunning = false;
      throw error;
    }

    void transition.finished.then(finishThemeTransition, finishThemeTransition);
  }

  // The theme in effect before a change: the control's value has already moved on by then.
  let previous: Theme = "system";

  onMount(() => {
    // Head.astro's bootstrap has applied the stored theme; read back what it chose.
    const explicitTheme = document.documentElement.dataset.theme;
    theme = previous =
      explicitTheme === "light" || explicitTheme === "dark" ? explicitTheme : "system";
  });
</script>

<SegmentedControl
  id="theme-toggle"
  class="us-segmented"
  aria-label="Theme"
  bind:value={theme}
  onValueChange={changeTheme}
>
  <SegmentedControlIndicator />
  {#each themes as item (item.value)}
    <Tooltip>
      <TooltipTrigger>
        {#snippet render({ props })}
          <SegmentedControlItem
            {...props}
            data-slot="segmented-control-item"
            value={item.value}
            aria-label={item.label}
            data-theme-option={item.value}
          >
            {#if item.value === "light"}
              <Sun class="size-[15px]" aria-hidden="true" />
            {:else if item.value === "dark"}
              <Moon class="size-[15px]" aria-hidden="true" />
            {:else}
              <Monitor class="size-[15px]" aria-hidden="true" />
            {/if}
          </SegmentedControlItem>
        {/snippet}
      </TooltipTrigger>
      <TooltipContent class="us-tooltip" side="bottom" sideOffset={8}>{item.label}</TooltipContent>
    </Tooltip>
  {/each}
</SegmentedControl>
