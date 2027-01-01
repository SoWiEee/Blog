import type { ImageMetadata } from "astro";
import type { WorkField } from "@/lib/types";
import {
  blocks,
  bug,
  cpu,
  gamepad,
  github as githubIcon,
  language,
  slides as slidesIcon,
  target,
  terminal,
  youtube,
} from "@/lib/icons";

// The Portfolio's works: the overview grid at /portfolio/ and a page for each at /portfolio/<id>/.
export interface Work {
  id: string;
  title: string;
  /** The rest of the title when the work has a name of its own. */
  subtitle?: string;
  type: string;
  /** Stands beside the type. */
  icon: string;
  /** What the overview can filter by. */
  fields: WorkField[];
  /** What the picture (src/assets/portfolio/<id>.webp) shows. */
  caption: string;
  points: string[];
  learning: string;
  links: { label: string; href: string; kind: "github" | "slides" | "video" }[];
}

const slides = (href: string) => ({
  label: "查看研究簡報",
  href,
  kind: "slides" as const,
});
const github = (repo: string) => ({
  label: "查看 GitHub 專案",
  href: `https://github.com/SoWiEee/${repo}`,
  kind: "github" as const,
});
const video = (href: string) => ({
  label: "觀看展示影片",
  href,
  kind: "video" as const,
});
export const works: Work[] = [
  {
    id: "kelpflux",
    icon: cpu,
    fields: ["ai", "systems"],
    title: "Kelpflux",
    subtitle: "GPU 工作負載智慧排程",
    type: "AI Infrastructure / Research",
    caption:
      "每張 GPU 以 MPS 切成四格 25% 的配額，排程器決定工作的順序與位置；前排是還在等待的工作。",
    points: [
      "共用 GPU 叢集遇到工作互搶資源時，光提高使用率還不夠：等待時間、長尾延遲與中斷代價也得一起考慮。這是我開始研究排程的問題。",
      "整合 Slurm 與 Kubernetes，加入彈性伸縮、GPU MPS 共用和 checkpoint-aware draining，再以深度強化學習選擇排程策略。",
      "在實驗室 2-GPU 叢集的中、重度負載下，平均工作完成時間（JCT）較 Backfill 改善約 8.1–12.0%；P99 與公平性仍有取捨。",
    ],
    learning: "這個專案讓我把『提出策略』推進到『建出系統、在實機上比較，並解釋數字為何可信』。",
    links: [github("Kelpflux")],
  },
  {
    id: "tiny-splatoon",
    icon: gamepad,
    fields: ["systems"],
    title: "漆彈多人遊戲",
    type: "C++ / Computer Graphics",
    caption: "兩隊用墨水搶地盤，地面、平台和方塊側面都塗得到。",
    points: [
      "我想知道圖學課學到的渲染技術，能不能不靠現成遊戲引擎，撐起一場真正可玩的多人對戰。",
      "以 C++17、OpenGL 4.5 自製渲染器與 GLSL 效果；用 GPU SplatMap 顯示塗地、CPU 網格計算碰撞與分數，再接上 Valve GameNetworkingSockets、miniaudio 和 ImGui。",
      "完成雙隊、180 秒一局的 3D 漆彈遊戲，從畫面到計分都能在同一場對戰中運作。",
    ],
    learning:
      "最難的不是單一特效，而是讓渲染、遊戲狀態與連線結果一致；這次實作把我對『系統整合』的理解從概念變成了除錯經驗。",
    links: [github("Tiny-Splatoon"), video("https://youtu.be/rS_o25PM3hM")],
  },
  {
    id: "ids-web3",
    icon: blocks,
    fields: ["security", "systems"],
    title: "區塊鏈入侵偵測系統",
    type: "Security / Systems",
    caption: "主機事件一筆筆寫上鏈；橘色那一塊是被標記的可疑事件。",
    points: [
      "課堂上的偵測規則若只停在主機端日誌，事後要怎麼追查事件有沒有被改過？我把『可追溯』當成期末專案的設計起點。",
      "蒐集 Windows Sysmon 與 Security Event Log，用 Frida 監控 DLL 載入，再以 Solidity 智慧合約記錄事件，透過 Flask／Vue 儀表板查詢。",
      "做出從端點採集、鏈上紀錄到網頁檢視的完整流程，而不只是一個孤立的偵測腳本。",
    ],
    learning: "做完才真正感受到：資安系統的價值也取決於證據能否留下、能否被別人讀懂。",
    links: [github("IDS-Web3"), video("https://youtu.be/NnRmWDPRw6Q")],
  },
  {
    id: "malware-detector",
    icon: bug,
    fields: ["security"],
    title: "Malware Detector",
    subtitle: "Windows 惡意行為偵測",
    type: "Malware Analysis / Endpoint Security",
    caption: "逐塊掃過程序的記憶體，找出帶有 MZ 標頭、卻不屬於任何已載入模組的可執行區塊。",
    points: [
      "Sysmon 會留下大量事件；TeamT5 寒假培訓時，我想釐清哪些行為值得再往程序記憶體追查。",
      "以 C++20 整合 Sysmon 事件、可疑操作觸發條件與程序記憶體掃描，將 process tampering、遠端執行緒與高權限程序存取串成可解釋的 finding。",
      "用掃描結果與短時間去重控制警報，而不只憑單一事件 ID 判定惡意；專案未宣稱真實環境的偵測率。",
    ],
    learning:
      "這段實作讓我開始把端點事件視為線索，再用程序狀態確認，而不是把一個可疑 API 當成完整證據。",
    links: [github("Malware-Detector")],
  },
  {
    id: "llm-languages",
    icon: language,
    fields: ["ai", "security"],
    title: "低資源語言與新語言的 LLM 繞過研究",
    type: "AI Security / Research",
    caption:
      "柱高是未加繞過手法時的拒絕率：英文 66.5% 最高，緬甸語 16.4% 最低。由左至右為英文、中文、爪哇語、緬甸語、泰語、越南語、塔加洛語、世界語。",
    points: [
      "如果安全測試大多用主流語言，模型碰到低資源語言或新造語言時，原本的防線還算數嗎？",
      "我在 AIS3 暑期營隊以多種模型測試跨語言 Prompt Injection，讓不同語言條件下的繞過情形可以放在一起比較。",
    ],
    learning:
      "比起只展示單次成功的提示詞，我更在意測試條件是否一致，能不能說明語言變化如何影響防護。",
    links: [slides("https://reurl.cc/QNeZjo")],
  },
  {
    id: "apt41",
    icon: target,
    fields: ["security"],
    title: "APT-41 攻擊鏈復現",
    type: "Threat Research / Security",
    caption: "一步推倒下一步，最後抵達目標主機：看的是整條鏈，不是單一張牌。",
    points: [
      "看懂一個漏洞，仍不足以看懂一次入侵；我想練習把分散的攻擊行動串成完整脈絡。",
      "在 AIS3 實驗環境復現 APT-41 相關攻擊鏈，依 MITRE ATT&CK 整理各階段 TTP，並逐步驗證攻擊流程。",
    ],
    learning:
      "最後留下的是一條可以講清楚的證據鏈，也讓我開始習慣從攻擊者的連續行動，而不是單點工具來分析威脅。",
    links: [slides("https://reurl.cc/6G8amb")],
  },
  {
    id: "cve-report",
    icon: terminal,
    fields: ["security"],
    title: "CVE 漏洞利用與攻擊流程報告",
    type: "Vulnerability Research / Security",
    caption:
      "網址裡的 %AD 被 Windows 轉成連字號，PHP 就把它當成參數執行；兩個漏洞的復現都以彈出小算盤收尾。",
    points: [
      "公開 PoC 能跑起來，不等於同學能理解漏洞如何形成；我希望把復現結果整理成可交接的攻擊流程。",
      "在資安課程攻防平台復現 CVE-2024-4577 與 CVE-2025-55182，擔任組長分工整理 PoC、漏洞報告與流程視覺化。",
    ],
    learning: "這次練習讓我把『自己打得出來』變成『其他人能依證據重現、理解並討論』。",
    links: [slides("https://reurl.cc/DYeKb6")],
  },
];

const images = import.meta.glob<ImageMetadata>("@/assets/portfolio/*.webp", {
  eager: true,
  import: "default",
});

export function workImage(id: string): ImageMetadata {
  const image = images[`/src/assets/portfolio/${id}.webp`];
  if (!image) throw new Error(`No portfolio picture for "${id}"`);
  return image;
}

/** The title on one line, for tiles, links and metadata. */
export const fullTitle = ({ title, subtitle }: Work) =>
  subtitle ? `${title} · ${subtitle}` : title;

export const linkIcons = {
  github: githubIcon,
  slides: slidesIcon,
  video: youtube,
};
