# figma-mcp-op

用 Claude Code + Figma MCP 在 OP-Dev Figma 檔案裡自動產生設計稿的專案記錄。

不同於一般程式 repo，這裡的「產出」活在 Figma 檔案裡；本 repo 保存**操作記錄、node ID 索引、設計規格與踩坑解法**，讓後續 session（或其他人）可以直接接手，不用重新摸索。

> 📚 **Skill 紀錄總覽：[SKILLS.md](SKILLS.md)** — 專案累積的 skill 索引、內容地圖、19 條守則的累積年表。

## Figma 檔案

- **檔案：** OP-Dev老地方
- **File key：** `YOUR_FIGMA_FILE_KEY`
- **URL：** https://www.figma.com/design/YOUR_FIGMA_FILE_KEY/

| Page | Node ID | 用途 |
|---|---|---|
| Jira-CARD | `13731:734` | 開發規格頁（2500+ 散落節點：截圖、矩形、文字，無 auto-layout），「發送簡訊」新舊版設計來源 |
| MCP TEST | `17295:1455` | MCP 實驗頁，元件與 RWD 設計稿都放這裡 |

## 產出：FBB-11100「自訂會員名稱」改版稿（2026-07-27）

MCP TEST 頁 Section「FBB-11100」（`17593:1792`）。上列＝現況底稿（clone 自 OP_all，已設 clipsContent），下列＝改版稿，中間為需求說明卡（`17596:2955`）。

| 稿件 | Node ID | 改版重點 |
|---|---|---|
| 現況 /member/:id/edit | `17593:1793` | — |
| 現況 /admin/orders | `17610:4378` | 2026-07-28 更新為有訂單狀態（訂單 2607271637505993） |
| 現況 /admin/order-invoices | `17593:2646` | 2026-07-28 更新為有發票資料樣態（3 筆待開立，資料列 `17627:1792`；OP_all 原稿同步汰換為 `17627:1850`） |
| 現況 /admin/group/order/:id/edit | `17660:1455` | 2026-07-29 新擷取：訂單編輯頁（訂單 2607271637505993，x=5040 y=120） |
| 現況 /next-gen/admin/member/list | `17661:1455` | 2026-07-29 新擷取：會員列表頁（7 筆會員，x=6640 y=120；sticky 底部工具列已移至 frame 底） |
| 改版 訂單編輯 | `17670:1792` | 訂單資訊卡 FB暱稱下插「自訂會員名稱」列（`17671:1792`，主色框，值 Conda Ra #A102）；註記 `17671:1797`（x=5040 y=1902） |
| 改版 會員列表 | `17671:1800` | 會員資訊最下列（IG 暱稱下方）加藍底標籤獨立一列：一般 Conda Ra #A102 `17671:2434`／最長 16 字 `17673:1792`（Willie 列）／最短「芸」`17671:2436`（鍾芸華列），3 有 4 無；全列高 +24（85 cell 帶狀位移）；註記 `17671:2438`（x=6640 y=1902） |
| 改版 會員編輯 | `17596:1792` | 會員資訊新增「自訂會員名稱」列（`17597:1792`，主色框＋註記） |
| 改版A 訂單管理 | `17610:4807` | 「手動新增訂單」Modal（`17599:1793`）：選會員自動帶出自訂名稱 |
| 改版B 訂單管理 | `17611:1792` | 列表表格新增「自訂會員名稱」欄（表頭 `17612:1797`／資料格 `17612:1799`，插於訂購/收件人與訂單金額之間、資訊欄縮 110px 讓位） |
| 改版 電子發票（原版已不存在） | `17648:2434` | 原 `17596:2645` 已被刪除，該位置（3400,1902）現為改版B 副本——疑似 Figma 內手動操作，待 Willie 確認 |
| 改版B 電子發票 | `17628:1792` | 有資料樣態＋訂購/收件人姓名下方顯示「自訂會員名稱」米黃標籤（雅玲姐/芳芳/小王，示意值）；註記 callout `17628:2178` |
| 改版C 電子發票 | `17631:1792` | 暱稱標籤底色改 #70A5BE 藍底白字（第四列 y=4400；原改版B 不動） |
| ~~改版C 訂單管理~~ | ~~`17631:2181`~~ | 已由 Willie 於 Figma 刪除（2026-07-30 整理；方向已收斂到改版D） |
| 混合樣態 電子發票 | `17632:1792` | 6 筆訂單、4 有暱稱 2 無（第五列 y=5600，frame 加高至 1240） |
| 混合樣態 訂單管理 | `17633:1792` | 5 筆訂單、3 有暱稱 2 無（frame 加高至 1288；底部工具列絕對定位需手動下移） |
| 改版D 訂單管理 | `17635:1792` | 取消獨立欄位，暱稱藍標籤（#70A5BE）併入訂購/收件人欄姓名下方；hover 提示模擬（tooltip `17639:1792`＋游標 `17639:1794`）；示範最短「芳」/最長折行；字數建議見註記 `17639:1795`（y=7000，section 擴至 8600） |

## 產出：簡訊發送頁面 RWD 設計稿（2026-07-03）

依據 Jira-CARD 頁的「發送簡訊」規格重繪，全 auto-layout，給前端工程師對照斷點行為。

| 稿件 | Node ID | 連結 |
|---|---|---|
| Desktop ≥1200px | `17386:1597` | [開啟](https://www.figma.com/design/YOUR_FIGMA_FILE_KEY/?node-id=17386-1597) |
| Tablet 768–1199px | `17389:1662` | [開啟](https://www.figma.com/design/YOUR_FIGMA_FILE_KEY/?node-id=17389-1662) |
| Mobile <768px | `17390:1727` | [開啟](https://www.figma.com/design/YOUR_FIGMA_FILE_KEY/?node-id=17390-1727) |
| RWD 規格卡 | `17394:1795` | 稿件上方，斷點/色票/控制項尺寸 |

### 截圖

| Desktop 1440 | Tablet 768 | Mobile 375 |
|---|---|---|
| ![desktop](assets/desktop-1440.png) | ![tablet](assets/tablet-768.png) | ![mobile](assets/mobile-375.png) |

原稿參考（Jira-CARD 手機版規格）：[assets/reference-jira-card-mobile.png](assets/reference-jira-card-mobile.png)

### RWD 規格摘要

- **Desktop ≥1200：** 左側欄固定 96px；內容 padding 32px；表單 label 靠左固定 110px 欄寬
- **Tablet 768–1199：** 側欄收合，改為 header 下方橫向導覽列（可橫向捲動）；表單維持 label 左置；padding 24px
- **Mobile <768：** label 移到欄位上方；下拉選單與 CTA 100% 寬；訂單列表隱藏「電話號碼」欄、可橫向捲動；頁籤列可橫向捲動；點數橫幅直向堆疊；padding 16px

### 色票（從 Jira-CARD 原稿節點取樣，非目測）

| 用途 | 色碼 |
|---|---|
| 主色（按鈕/強調） | `#EB8B6D` |
| 標籤藍（插入標籤/分頁） | `#4D76E2` |
| 側欄 | `#7CA3BB` |
| Header | `#DDBE94` |
| 點數橫幅底 | `#FBF8E5` |
| 輸入框邊框 | `#AEB5BC` |
| 文字 | `#757577`（label）/ `#35393F`（內容） |
| 警示紅 | `#E25C5C` |

字型：**Inter**（原稿即用 Inter，中文 fallback 交給系統）。控制項：輸入框高 36px・radius 4；主按鈕 36–42px・radius 6；表格列高 44px。

## 本地元件（MCP TEST 頁）

重複元素都做成 component，文字用 component property 覆寫（`instance.setProperties()`）：

| 元件 | Set/Node ID | Text Prop | Variants |
|---|---|---|---|
| SMS/Button | `17385:1605` | `label#17385:0` | primary `17385:1597` / outline `17385:1599` / gray `17385:1601` / tag `17385:1603` |
| SMS/Select | `17385:1606` | `value#17385:5` | — |
| SMS/DateInput | `17385:1610` | `value#17385:6` | — |
| SMS/Checkbox | `17385:1616` | `label#17385:7` | — |
| SMS/Toggle | `17385:1619` | — | off state |
| SMS/Tab | `17385:4211` | `label#17385:8` | active `17385:4207` / inactive `17385:4209` |
| SMS/NavItem | `17385:4222` | `label#17385:11` | active `17385:4212` / inactive `17385:4217` |

## 踩坑與解法（詳見 HISTORY.md）

1. **平行發兩個 `use_figma` 會斷線**（socket closed）→ 對此檔一次只發一個呼叫
2. **`get_metadata` 對整頁會爆量**（Jira-CARD 回 90 萬字元）→ 改用 `use_figma` 讀取腳本抓需要的欄位
3. **散落元素截圖不到**（原稿表單元素是 page 層級 loose nodes，截 Group 只有背景）→ 建臨時 `createSlice()` 蓋住區域再 `screenshot()`，截完刪掉
4. **`layoutMode` 翻轉後高度卡死**（HORIZONTAL→VERTICAL 後 `primaryAxisSizingMode` 停在 FIXED，內容被裁切）→ 用 `layoutSizingVertical = "HUG"` 才會生效

## 已知限制

- ~~側欄導覽 icon 是統一佔位圖示~~ → 2026-07-30 已從 StyleGuideLine「MainFunction-icon」圖庫（`5834:11893`，21 個向量元件）補上正確 icon：MCP TEST 16 frames×151 顆＋OP_all 43 frames×430 顆；COMPONENT 用 createInstance、INSTANCE/GROUP 用 clone，28×28 置於 label 上方。全球供貨/方案管理圖庫無對應 icon 維持無圖
- 表格在窄尺寸以裁切表示橫向捲動，無互動 prototype


## 開團管理 搜尋＋排序（2026-11-16）

MCP TEST Section「開團管理-搜尋團別名稱＋排序」`17918:5244`：現況 `17918:5245`／改版 `17918:6254`／排序下拉 `17918:7485`／搜尋框 `17918:7488`／需求卡 `17918:7495`
