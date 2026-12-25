# SKILLS.md — Skill 紀錄總覽

Figma MCP OP 專案累積的 skill 集中索引。想回顧「這個專案學到了什麼、規範放在哪」從這裡進入。

> **維護規則**：每新增/修改一個 skill，或 skill 內新增守則，都要回來更新此檔（索引表＋累積年表），並照工作流程 push + 更新 HISTORY.md。

---

## Skill 索引

| Skill | 建立日 | 正本位置 | Repo 副本 | 用途 |
|---|---|---|---|---|
| `op-style` | 2026-07-07 | `~/.claude/skills/op-style/SKILL.md` | [`skills/op-style/SKILL.md`](skills/op-style/SKILL.md) | OP 專屬 Figma 風格規範＋操作守則 |

**同步規則**：正本在 `~/.claude/skills/`（Claude Code 實際載入的），repo 副本是備份與版本記錄。每次改動後兩邊要 diff 確認同步（`diff ~/.claude/skills/op-style/SKILL.md skills/op-style/SKILL.md`）。

---

## op-style 內容地圖

skill 本體很長，這是分區導覽（行號依 2026-07-30 版）：

| 區塊 | 內容 |
|---|---|
| 適用範圍／開工流程 | 何時觸發、StyleGuideLine 是唯一事實來源、產出放 MCP TEST 頁 |
| 檔案座標 | file key `YOUR_FIGMA_FILE_KEY`、四頁 page id |
| 色票 | 21 個 token（主色鮭橘 `#EB8B6D` 等），皆從原稿取樣驗證 |
| 字型與字級 | Inter、14px 主力字級階層 |
| 控制項規格 | 輸入框/按鈕/表格/頁籤/Modal 尺寸與圓角慣例 |
| 既有元件 | SMS/* 元件 7 組（node ID＋text prop），一律引用不重畫 |
| RWD 慣例 | 三斷點（Desktop/Tablet/Mobile）版型規則 |
| **操作守則 #1–#19** | 歷次踩坑結晶（見下方年表）|
| 圖庫資源 | MainFunction-icon 圖庫 21 顆側欄 icon 的引用方式 |

---

## 守則累積年表

19 條操作守則不是一次寫成的，是一個多月實戰慢慢踩出來的。依時間回顧：

### 2026-07-03 — 簡訊發送 RWD 設計稿（專案起點）
- **#1** 對此檔一次只發一個 `use_figma`（平行呼叫 socket 斷線）
- **#2** 不要對整頁跑 `get_metadata`（Jira-CARD 爆 90 萬字元）
- **#3** 散落節點截圖用臨時 `createSlice()`
- **#4** 翻轉 layoutMode 後用 `layoutSizingVertical = "HUG"`
- **#5** 顏色從原稿節點取樣 fills，不目測；排除標註色
- **#6** 分段截圖驗證、全 auto-layout、禁絕對座標排版

### 2026-07-07 — skill 正式建檔
- 色票/字級/元件/RWD 規範彙整成 `op-style`
- **#7** 推進後必 push + 更新 HISTORY.md

### 2026-07-08 ~ 07-15 — 全站擷取管線（OP_all 45 frames）
- `generate_figma_design` 五坑：capture ID 約 1 小時過期（410）、promise 永不 resolve（改監聽 submit 200）、CSP 只攔 document 型、nodeId 指定 Section 無效、頁面圖片多會 413（`blockImages`）→ 記在 HISTORY 2026-07-08 章節
- **#8** 擷取稿 clone 後設 `clipsContent = true`（防選單 overlay 溢出遮鄰稿）

### 2026-07-23
- **#9** `get_metadata` 不帶 nodeId 列頁面會漏頁 → 直接用記錄的 page id

### 2026-07-28 — FBB-11100 改版稿期間
- **#10** VERTICAL auto-layout 疊 overlay 要先設 `layoutPositioning = "ABSOLUTE"`
- **#12** clone 的 frame 內新建節點回傳 ID 會錯位 → 跨呼叫先用 findAll 重驗身分

### 2026-07-29 — 正式站重擷取
- **#13** 擷取稿必做「表單控件體檢」：html-to-design 系統性遺失 `<select>` 選中文字、FontAwesome 變豆腐、IMAGE paint 殘留馬賽克（16 frame/61 空下拉全修）
- **#14** OP 登入時效僅 4 小時，FB OAuth 自動續期＋選 buydogcat 商城（capture 工具已內建）
- **#15** 舊版 admin 未登入直接 404（不導登入頁），submit 200 不可信 → 必看 capture_debug 截圖＋驗關鍵文字

### 2026-07-30 — 側欄 icon 補齊＋批次操作教訓
- **#11** 縮放 clone 的 INSTANCE 用 `rescale()` 不要 `resize()`（icon 爆大案例）
- **#16** auto-layout 兩個靜默陷阱：子節點 x/y 賦值被忽略、resize 拉高會彈回
- **#17** 插列/加高後必驗下游間距（兄弟容器不會跟著長、絕對定位 footer 不位移）
- **#18** 批次操作三原則：已存在偵測要完備（`absoluteRenderBounds` 最保險）、關鍵字過濾防誤殺、完成後抽樣截圖
- **#19** 自訂會員名稱全站統一規則（16 中文字上限，Willie 制定）

---

## 相關記錄

- [README.md](README.md) — node ID 索引、產出清單
- [HISTORY.md](HISTORY.md) — 完整討論歷程與決策脈絡（每條守則的原始案發現場）
- 記憶系統：`~/.claude/projects/-Users-you/memory/project_figma_mcp_op.md`
