export interface PostFrontmatter {
  title: string;
  pubDate: string;
  tags?: string[];
  description?: string;
  archived?: boolean;
  pinned?: boolean;
  layout?: string;
}

export type Theme = "light" | "dark" | "system";

export interface PostTag {
  name: string;
  url: string;
}

export interface PostSummary {
  pinned?: boolean;
  title: string;
  url: string;
  description?: string;
  pubDate: string;
  formattedDate: string;
  readingTime: string;
  tags: PostTag[];
}

export interface YearSummary {
  year: string;
  count: number;
}

export interface TagSummary extends PostTag {
  count: number;
}

export type WorkField = "security" | "ai" | "systems";

/** A Portfolio work as its card needs it: plain data, so it can cross into the hydrated explorer. */
export interface WorkSummary {
  id: string;
  title: string;
  /** The title in the pieces a line may break between. */
  titleWords: string[];
  type: string;
  /** SVG source from `@/lib/icons`. */
  icon: string;
  fields: WorkField[];
  url: string;
  image: { src: string; srcset: string; sizes: string; width: number; height: number };
  /** Only the first work, which is shown at length. */
  featured?: { outcome: string; links: { label: string; href: string; icon: string }[] };
}
