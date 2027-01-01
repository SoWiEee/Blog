<script lang="ts">
  import Check from "@icons/keyline-icons/check";
  import Copy from "@icons/keyline-icons/copy";
  import { Tooltip, TooltipContent, TooltipTrigger } from "@ui-sdk/svelte/tooltip";

  interface Props {
    /** Read when pressed, so it is always the code on the page. */
    getText: () => string;
  }

  let { getText }: Props = $props();
  let copied = $state(false);
  let resetTimer: ReturnType<typeof setTimeout> | undefined;

  async function copy() {
    try {
      await navigator.clipboard.writeText(getText());
    } catch {
      return;
    }

    copied = true;
    clearTimeout(resetTimer);
    resetTimer = setTimeout(() => (copied = false), 1500);
  }
</script>

<!-- The tooltip stays open on a press, so it can say that the copy worked. -->
<Tooltip closeOnPress={false} type="description">
  <TooltipTrigger
    class="code-block__copy us-button"
    data-icon="only"
    data-size="sm"
    data-copied={copied ? "" : undefined}
    aria-label="Copy code"
    onclick={copy}
  >
    <Copy class="code-block__icon" aria-hidden="true" />
    <Check class="code-block__icon code-block__icon--done" aria-hidden="true" />
  </TooltipTrigger>
  <TooltipContent class="us-tooltip" side="left" sideOffset={6}>
    {copied ? "Copied" : "Copy code"}
  </TooltipContent>
</Tooltip>
<span class="sr-only" role="status">{copied ? "Copied" : ""}</span>
