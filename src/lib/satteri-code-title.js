export default function satteriCodeTitle() {
  return {
    mdast: {
      name: "code-title-metadata",
      code(node, ctx) {
        const meta = node.meta ?? "";
        const match = meta.match(
          /(?:^|\s)title=(?:"([^"]*)"|'([^']*)'|([^\s]+))/,
        );
        const title = match?.[1] ?? match?.[2] ?? match?.[3] ?? null;
        const titles = (ctx.data.codeTitles ??= new Map());
        const code = node.value.replace(/\n$/, "");
        const queue = titles.get(code) ?? [];
        queue.push(title);
        titles.set(code, queue);
      },
    },
    hast: {
      name: "code-title-caption",
      element: {
        filter: ["pre"],
        visit(node, ctx) {
          const classes = node.properties?.class;
          if (
            typeof classes !== "string" ||
            !classes.split(/\s+/).includes("astro-code")
          )
            return;

          const code = ctx.textContent(node);
          const title = ctx.data.codeTitles?.get(code)?.shift();
          if (!title) return;

          ctx.replaceNode(node, {
            type: "element",
            tagName: "figure",
            properties: { className: ["code-figure"] },
            children: [
              {
                type: "element",
                tagName: "figcaption",
                properties: { className: ["code-figure__caption"] },
                children: [{ type: "text", value: title }],
              },
              node,
            ],
          });
        },
      },
    },
  };
}
