---
layout: ../../layouts/MarkdownPostLayout.astro
pubDate: "2026-09-03"
title: My AI Agent Workflow
published: 2026-09-03
description: ''
image: ''
tags: [Note]
category: ''
draft: false 
lang: ''
---

# Introduction


# Development

1. 使用 grill-me / grill-with-docs 對齊上下文
2. 使用 to-spec 產出規格文件，務必人工審核一次
3. 通過後使用 to-tickets 垂直切片拆分任務，每個 ticket 可獨立交付執行
4. 分派 subagent 執行 implement，一個 ticket 一個 subagent，以 worktree 隔離併發執行，內部是 TDD + Code-Review
5. 做 PR 級的 review，最後人工 CR 把關。

> 如果單一文件的小改動、邊界清楚，執行 main agent 快速改動即可

## Matt Pocock Skills

- [mattpocock/skills](https://github.com/mattpocock/skills)
- grill-me：蘇格拉底式追問，把模糊想法問清楚
- grill-with-docs：前者的加強版，逐條詢問對齊的同時，落實 ADR 和術語表
- to-spec：把對齊結果寫成規格文件
- to-tickets：把規格拆成垂直切片的 tickets，帶有依賴 DAG
- implement：subagent 拉取 ticket 實作，內部執行 TDD 和 code-review，自己修到通過審核

```bash
claude plugins install mattpocock-skills
npx skills@latest add mattpocock/skills
```

## Ponytail

- [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail)
- 最近幾個月的 Codex/Cluade 模型都會過度工程化和防禦性設計

```bash
claude plugin marketplace add DietrichGebert/ponytail
claude plugins install ponytail@ponytail

codex plugin marketplace add DietrichGebert/ponytail
codex plugin add ponytail@ponytail
```

# Daily
