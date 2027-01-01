import {
  bugTone,
  cpuTone,
  flagTone,
  languageTone,
  micTone,
  podiumTone,
  targetTone,
  trophyTone,
} from "@/lib/icons";

// The Portfolio page's timeline and results. Every entry comes from a published post; `post` names it.
export interface Experience {
  /** Shown as written; `date` is the machine-readable month. */
  when: string;
  date: string;
  title: string;
  icon: string;
  detail: string;
  post?: string;
}

export interface Award {
  result: string;
  icon: string;
  title: string;
  when: string;
  date: string;
  post?: string;
}

export const experiences: Experience[] = [
  {
    when: "2026.10",
    date: "2026-10",
    title: "研討會論文發表",
    icon: micTone,
    detail: "把畢業專題 Kelpflux 整理成論文投稿，並到場報告 GPU 工作負載排程的研究。",
    post: "2026-recap",
  },
  {
    when: "2026 暑假",
    date: "2026",
    title: "AIS3 暑期營隊",
    icon: languageTone,
    detail: "研究低資源語言與新造語言能不能繞過 LLM 的安全防線。",
    post: "2026-recap",
  },
  {
    when: "2026 寒假",
    date: "2026",
    title: "TeamT5 資安培訓營",
    icon: bugTone,
    detail: "五天的威脅情資、逆向與端點偵測訓練，製作 Windows 惡意行為偵測器。",
    post: "teamt5-security-camp-2026",
  },
  {
    when: "2025.07 – 08",
    date: "2025-07",
    title: "AIS3 暑期培訓",
    icon: targetTone,
    detail: "七天的跨域組訓練，帶領組員完成 APT41 攻擊鏈復現。",
    post: "ais3-2025-camp-review",
  },
  {
    when: "2025.07",
    date: "2025-07",
    title: "HPCxAI 夏令營",
    icon: cpuTone,
    detail: "清大與國網中心合辦，學習平行程式設計與 GPU 加速。",
    post: "hpcxai-camp-review",
  },
];

export const awards: Award[] = [
  {
    result: "業界潛力獎、組別第一、AI 協作獎",
    title: "畢業專題發表",
    icon: trophyTone,
    when: "2026.12",
    date: "2026-12",
    post: "2026-recap",
  },
  {
    result: "台灣第 8 名",
    title: "Flare-On 12 逆向工程挑戰賽",
    icon: flagTone,
    when: "2025.10",
    date: "2025-10",
    post: "flare-on-12-writeup",
  },
  {
    result: "團體第三名",
    title: "HPCxAI 夏令營競賽",
    icon: podiumTone,
    when: "2025.07",
    date: "2025-07",
    post: "hpcxai-camp-review",
  },
];

export const certificates = [
  {
    name: "eJPT",
    href: "https://ine.com/security/certifications/ejpt-certification",
  },
  {
    name: "Google 資安證照",
    href: "https://www.coursera.org/professional-certificates/google-cybersecurity",
  },
];
