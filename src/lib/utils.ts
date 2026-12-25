export { cn } from "cn";

export type WithElementRef<T, U extends HTMLElement = HTMLElement> = T & {
  ref?: U | null;
};

export type WithoutChildren<T> = T extends { children?: unknown }
  ? Omit<T, "children">
  : T;

/** Chinese strokes fill the em box: display titles that hold any take looser tracking and leading. */
export const titleTracking = (title: string) =>
  /\p{Script=Han}/u.test(title) ? "tracking-[-0.02em] leading-[1.2]" : "";

export function yearSectionId(year: string) {
  return `year-${year.toLowerCase()}`;
}

export function formatDate(value: string) {
  const date = new Date(value);

  if (Number.isNaN(date.getTime())) return value;

  return Intl.DateTimeFormat("en-US", {
    month: "short",
    day: "2-digit",
    year: "numeric",
    timeZone: "UTC",
  }).format(date);
}
