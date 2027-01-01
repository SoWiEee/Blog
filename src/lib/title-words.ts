/** Splits a title where a line may break: between Chinese words, never inside one. */
export function titleWords(title: string) {
  const parts: string[] = [];
  let previousIsWord = false;
  for (const { segment, isWordLike = false } of new Intl.Segmenter("zh-Hant", {
    granularity: "word",
  }).segment(title)) {
    if (parts.length > 0 && !(isWordLike && previousIsWord)) {
      parts[parts.length - 1] += segment;
    } else {
      parts.push(segment);
    }
    previousIsWord = isWordLike;
  }
  return parts;
}
