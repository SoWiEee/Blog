import type { PostSummary, TagSummary } from "./types";
import { tagUrl } from "./posts";

export type SearchDataMode = "worst" | "empty" | "one" | "large";

const tagNames = [
  "Misc",
  "CTF",
  "frontend",
  "customer-feedback-from-enterprise-onboarding",
  "Benachrichtigungseinstellungen",
  "設計與實作筆記",
  "écriture",
  "研究方法",
  "生活",
  "🔐 Security",
  "Astro",
  "Reading",
];

function post(
  title: string,
  id: string,
  overrides: Partial<PostSummary> = {},
): PostSummary {
  return {
    title,
    url: `${import.meta.env.BASE_URL}posts/${id}`,
    description:
      "Notes on a small experiment, what changed, and what I learned while building it.",
    pubDate: "2026-06-12",
    formattedDate: "Jun 12, 2026",
    readingTime: "5 min read",
    tags: [{ name: "Misc", url: tagUrl("Misc") }],
    ...overrides,
  };
}

const stressPosts: PostSummary[] = [
  post(
    "從第一次寫 Astro 網站，到整理所有文章、標籤與搜尋體驗：一份包含設計決策、踩坑紀錄和後續想法的完整筆記",
    "astro-writing-notes-complete-guide",
    {
      description:
        "這篇整理了從內容搬遷、版面調整到部署的過程，也記下那些小到很容易忘記、卻會影響閱讀體驗的細節。",
      tags: tagNames.map((name) => ({ name, url: tagUrl(name) })),
    },
  ),
  post(
    "Benachrichtigungseinstellungen in a multilingual interface",
    "multilingual-notification-settings",
    {
      description:
        "A long compound word can appear in a title or category without any intentional line breaks.",
      tags: [
        {
          name: "Benachrichtigungseinstellungen",
          url: tagUrl("Benachrichtigungseinstellungen"),
        },
      ],
    },
  ),
  post("J", "j-note", {
    description: undefined,
    tags: [],
    readingTime: "1 min read",
  }),
  post("", "untitled-draft", {
    description: undefined,
    tags: [],
    pubDate: "",
    formattedDate: "",
    readingTime: "1 min read",
  }),
  post("寫給未来的自己 👩🏽‍💻 — café, naïve, résumé", "future-self-notes", {
    description:
      "A short note mixing Chinese, Japanese, English, emoji, and accented Latin text.",
    pubDate: "2028-01-01",
    formattedDate: "Jan 1, 2028",
    tags: [{ name: "écriture", url: tagUrl("écriture") }],
  }),
  post("How a mistyped publication date appears", "mistyped-publication-date", {
    pubDate: "2026-13-40",
    formattedDate: "Invalid Date",
    description:
      "The Markdown frontmatter is parsed as a string and has no date validation here.",
  }),
  post("An unusually long article preview", "long-article-preview", {
    description:
      "The migration from an older blog uncovered many ordinary details worth keeping: dates, excerpts, tags, quotations, headings, footnotes, code blocks, image captions, and long multilingual text. "
        .repeat(8)
        .trim(),
  }),
  post("Seán O'Brien-Ó Súilleabháin's notes on reading", "sean-reading-notes", {
    description:
      "What I learned from revisiting my reading notes after a year away.",
  }),
];

export function getSearchStressPosts(mode: SearchDataMode): PostSummary[] {
  if (mode === "empty") return [];
  if (mode === "one")
    return [
      post("J", "single-short-post", { description: undefined, tags: [] }),
    ];
  if (mode === "worst") return stressPosts;
  return Array.from({ length: 1284 }, (_, index) => {
    const number = index + 1;
    const source = stressPosts[index % stressPosts.length];
    return {
      ...source,
      title: `${source.title || "Untitled note"} · ${number}`,
      url: `${import.meta.env.BASE_URL}posts/stress-article-${String(number).padStart(4, "0")}`,
      tags: index % 11 === 0 ? [] : source.tags,
    };
  });
}

export function getSearchStressTags(posts: PostSummary[]): TagSummary[] {
  const names = [
    ...new Set(posts.flatMap((entry) => entry.tags.map((tag) => tag.name))),
  ];
  return names.map((name) => ({
    name,
    url: tagUrl(name),
    count: posts.filter((entry) => entry.tags.some((tag) => tag.name === name))
      .length,
  }));
}
