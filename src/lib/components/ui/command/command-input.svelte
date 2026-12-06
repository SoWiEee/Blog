<script lang="ts">
	import { Command as CommandPrimitive } from "bits-ui";
	import SearchIcon from "@icons/lucide/search";
	import { cn } from "$lib/utils.js";
	import { glassLens } from "$lib/glisse/lens.svelte";

	let {
		ref = $bindable(null),
		class: className,
		value = $bindable(""),
		...restProps
	}: CommandPrimitive.InputProps = $props();
</script>

<!-- A Glisse field (lg-glass lg-input) at the palette's top -->
<div data-slot="command-input-wrapper" class="p-2 pb-1">
	<div class="lg-glass lg-input max-w-none" data-size="lg" {@attach glassLens(() => null)}>
		<span class="lg-input-icon" aria-hidden="true">
			<SearchIcon strokeWidth={1.5} />
		</span>
		<CommandPrimitive.Input
			bind:value
			bind:ref
			data-slot="command-input"
			class={cn("disabled:cursor-not-allowed disabled:opacity-50", className)}
			{...restProps}
		/>
	</div>
</div>
