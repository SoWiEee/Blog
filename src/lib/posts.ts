import { type HastNode, markdownToHast } from "satteri";
import { parse } from "yaml";
import { normalizePostFrontmatter } from "./post-frontmatter";
import { formatDate } from "./utils";
import {
  markdownIdFromGlobKey,
  readingTime,
  urlFromBase,
} from "./server-utils";
import type { PostFrontmatter, PostSummary, TagSummary } from "./types";

interface PostEntry {
  path: string;
  source: string;
  frontmatter: PostFrontmatter;
}

const base = import.meta.env.BASE_URL;
const posts = Object.entries(
  import.meta.glob<string>("@/pages/posts/*.md", {
    eager: true,
    import: "default",
    query: "?raw",
  }),
)
  .map(([path, source]) => ({
    path,
    source,
    frontmatter: parseFrontmatter(path, source),
  }))
  .sort((a, b) => b.frontmatter.pubDate.localeCompare(a.frontmatter.pubDate));

function parseFrontmatter(path: string, source: string): PostFrontmatter {
  const match = /^---\r?\n([\s\S]*?)\r?\n---(?:\r?\n|$)/.exec(source);
  if (!match) throw new Error(`Missing Markdown frontmatter: ${path}`);
  return normalizePostFrontmatter(parse(match[1]));
}

export function tagUrl(name: string) {
  return `${urlFromBase(base, "tags")}?tag=${encodeURIComponent(name)}`;
}

function toPostSummary(post: PostEntry): PostSummary {
  const { title, description, pubDate, pinned, tags = [] } = post.frontmatter;

  return {
    title,
    url: urlFromBase(base, `posts/${markdownIdFromGlobKey(post.path)}`),
    description,
    pubDate,
    pinned,
    formattedDate: formatDate(pubDate),
    readingTime: readingTime(post.source),
    tags: tags.map((name) => ({ name, url: tagUrl(name) })),
  };
}

function inlineText(node: HastNode): string {
  if (node.type === "text") return node.value;
  if (node.type !== "element") return "";
  if (node.tagName === "br") return " ";
  return node.children.map(inlineText).join("");
}

function postExcerpt(source: string): string | undefined {
  const tree = markdownToHast(source, {
    features: { frontmatter: true },
    position: false,
  });
  if (tree.type !== "root") return;

  const quoteParagraphs = tree.children.flatMap((node) =>
    node.type === "element" && node.tagName === "blockquote"
      ? node.children
      : [],
  );

  for (const node of [...tree.children, ...quoteParagraphs]) {
    if (node.type !== "element" || node.tagName !== "p") continue;
    const text = inlineText(node).replace(/\s+/g, " ").trim();
    if (!text) continue;
    const characters = Array.from(text);
    return characters.length > 180
      ? `${characters.slice(0, 179).join("").trimEnd()}…`
      : text;
  }
}

export function getPostSummaries({
  includeExcerpt = false,
} = {}): PostSummary[] {
  return posts.map((post) => {
    const summary = toPostSummary(post);
    if (includeExcerpt && !summary.description?.trim()) {
      summary.description = postExcerpt(post.source);
    }
    return summary;
  });
}

export function getTagSummaries(): TagSummary[] {
  const names = [
    ...new Set(posts.flatMap((post) => post.frontmatter.tags ?? [])),
  ];

  return names
    .map((name) => ({
      name,
      url: tagUrl(name),
      count: posts.filter((post) => post.frontmatter.tags?.includes(name))
        .length,
    }))
    .sort((a, b) => a.name.localeCompare(b.name));
}
