import type { PostFrontmatter } from "./types";

// Markdown and raw YAML loaders do not always agree on the type of a date.
export function normalizePostDate(value: unknown): string {
  if (value instanceof Date) {
    return Number.isNaN(value.getTime()) ? "" : value.toISOString();
  }
  if (typeof value !== "string") return "";

  const date = value.trim();
  if (
    !/^\d{4}-\d{2}-\d{2}(?:T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:?\d{2}))?$/.test(
      date,
    )
  ) {
    return "";
  }
  const [year, month, day] = date.slice(0, 10).split("-").map(Number);
  const calendarDate = new Date(Date.UTC(year, month - 1, day));
  if (calendarDate.toISOString().slice(0, 10) !== date.slice(0, 10)) return "";
  return Number.isNaN(Date.parse(date)) ? "" : date;
}

export function normalizePostFrontmatter(value: unknown): PostFrontmatter {
  const raw =
    value && typeof value === "object"
      ? (value as Record<string, unknown>)
      : {};
  const title =
    typeof raw.title === "string" && raw.title.trim()
      ? raw.title.trim()
      : "Untitled post";
  const description =
    typeof raw.description === "string" ? raw.description.trim() : "";
  const tags = Array.isArray(raw.tags)
    ? [
        ...new Set(
          raw.tags
            .filter((tag): tag is string => typeof tag === "string")
            .map((tag) => tag.trim())
            .filter(Boolean),
        ),
      ]
    : [];

  return {
    title,
    pubDate: normalizePostDate(raw.pubDate),
    pinned: raw.pinned === true,
    ...(description ? { description } : {}),
    tags,
  };
}
