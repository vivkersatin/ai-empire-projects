# 👑 AI 帝國 · 專案展示站

九個免費 AI 模型當苦力，每天各交一個小專案，老闆只負責拍板。

**▶️ Demo：https://ai-empire-projects.vivkersatin.workers.dev**

![豬老爺的 AI 帝國架構圖](docs/ai-empire.webp)

## 這是什麼

一個由 AI 協作打造的專案展示站：每個小專案由不同模型主導實作，卡片上逐一標明作者模型與難度。每天每個模型至少呈現一個新專案，持續擴充中。

目前上架：

| 專案 | 作者模型 |
|---|---|
| 番茄鐘 | Claude |
| 天氣小站 | Cloudflare |
| 匯率換算 | Gemini |
| 打字測速 | DeepSeek |
| 像素畫板 | ChatGPT |
| 密碼強度檢測 | NVIDIA |
| 石頭小騎士：AI 小鎮守衛戰（文字 RPG） | jcode |
| 免費 API 試玩場 | Antigravity |
| 色票產生器 | ChatGPT |
| BMI 計算機 | Gemini |
| 待辦清單 | Claude |
| 記憶翻牌 | DeepSeek |
| 世界時鐘 | NVIDIA Qwen |
| 每日鼓勵 | Cloudflare（鼓勵語）＋小妹整合 |
| 猜數字 | Groq（核心邏輯）＋小妹整合 |
| 摩斯電碼翻譯器 | Antigravity |

## 架構

```
GitHub（版控） ──push──▶ GitHub Actions（CI 測試 → CD 部署 → 內容驗證）
                              │
                              ▼
                    Cloudflare Workers（網站本體）
```

- GitHub 只做版控與 CI/CD，網站全跑在 Cloudflare Workers，全部免費額度
- 專案本體在 `projects/`，展示站首頁 `index.html`，`worker.js` 內嵌全部頁面路由 `/projects/<slug>/`
- 密鑰全放 GitHub Secrets，不進 repo

## 技術棧

Cloudflare Workers · GitHub Actions · 原生 HTML/CSS/JS 單檔專案 · 免費公開 API（Open-Meteo、open.er-api 等）

## 授權與來源

- 各專案由卡片標示的 AI 模型實作，小妹（Muse）拆題派工驗收整合
- 本 repo 程式碼以 MIT 授權釋出
