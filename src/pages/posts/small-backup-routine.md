---
layout: ../../layouts/MarkdownPostLayout.astro
title: "離開書桌前的備份習慣"
pubDate: "2026-11-30"
tags: ["工具", "排版測試"]
description: "用一段簡短的 Git 檢查流程收尾，並把額外說明收進折疊區塊。"
---

以前我會在桌面留一排「最新版」檔案。開始用 Git 之後，收工前我會先看今天改了哪些檔案，再決定哪些改動值得留下一筆紀錄。

## 關電腦前的兩個指令

1. 用 `git status --short` 看有哪些檔案改過。
2. 用 `git diff --stat` 確認改動的範圍，再逐個檢查和存檔。

```sh
git status --short
git diff --stat
```

<details>
<summary>遇到剛新增的檔案怎麼看？</summary>

未追蹤的檔案會在狀態清單裡標成 `??`。我會先打開它確認內容，再用 `git add` 把檔案加到下一筆提交。

</details>

做完這些，我會在筆記上寫下明天要接著處理的一件事。隔天開電腦時，就能從那一行開始。
