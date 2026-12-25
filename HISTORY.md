# HISTORY

依時間倒序記錄每次推進的討論歷程與決策脈絡。

---

## 2026-09-21（續）— LINE 社群擴充到 8 張稿＋登入頁補收錄進 OP_all

### 補收錄：登入頁（本 repo 的結構性盲區）

Willie 要求把登入頁收錄到 OP_all。查 `captures_map.json`（46 筆）**確認沒有**——原因是**擷取管線的流程是「先確保登入再爬」（`ensure_logged_in`），所以登入頁本身永遠抓不到**：工具一進登入頁就會把自己導走。`tools/capture_to_figma.py capture` 對這頁不適用。

同理，**營運中心的「渠道分析」也沒被收錄**——它是 JS 頁籤，屬既有已知的爬蟲盲區。

**解法：手工重建。** 在 OP_all 新增 section **`02 登入頁 admin-login` (`17916:3999`)**，位置 x=20800,y=0（頁面現有 16 個 3000×4600 的 section 網格，maxX=20480）；內含 frame `/next-gen/admin-login` (`17916:4000`)。左側藍色斜切面板用 `createVector` 的 `vectorPaths` 畫（`M 0 0 L 875 0 L 700 900 L 0 900 Z`）。**插畫是 SVG 圖，未複製，以佔位塊標示。**

### 產出：LINE 社群系列擴充到 8 張（檔案 `lHnqOlIiZtH98ub5zWT2JD`，x=2330）

| # | 稿 | Node | y | 高 |
|---|---|---|---|---|
| ① | 新增渠道 — 加入 LINE 社群 | `268:265` | 33000 | 808 |
| ② | 渠道管理列表 — 新增 LINE 社群 | `270:265` | 34100 | 872 |
| ③ | 新增團別 — 渠道選擇加入 LINE 社群 | `271:265` | 35300 | 725 |
| ④ | 登入頁 — 新增 LINE 登入 | `272:265` | 36400 | 920 |
| ⑤ | 渠道分析 — 新增 LINE 社群 | `273:265` | 37500 | 738 |
| ⑥ | 團別內頁 — LINE 社群記事本模式 | `274:265` | 38500 | 650 |
| ⑦ | 全團訂單管理 — LINE 社群案例 | `275:265` | 39500 | 734 |
| ⑧ | 訂單明細 — LINE 社群案例（含留言追溯） | `276:265` | 40600 | 806 |

驗證：八張垂直間距 180~375px，**無重疊**。

### 設計決策

**④ 登入頁**：LINE 登入置於 FB 之下、`or` 分隔線之上，與第三方登入同群組。**兩者並存不互斥**——OP 後台本身走 FB OAuth，不能讓使用者誤以為要二選一。

**⑥ 團別內頁**：FB 團型的「商品貼文」在社群團型改為「**記事本貼文**」，欄位直接對應 schema：`note_card_name`＋`product_content` → 貼文內容欄，`+1 留言數` 取代 FB 的留言數。FB 的「貼上 Po 文連結前往結單」換成「**匯入記事本留言**」按鈕＋顯示最後匯入時間——因為社群是人工批次匯入而非即時。列表刻意放一筆「尚未匯入」的貼文呈現該狀態。

**⑦ 訂單管理**：新增「所有渠道」篩選；**刻意各列一筆呈現社群訂單的三種真實狀態**——①已綁定會員（正常）②未綁定（只有 `comment_member` 暱稱、無法通知，列底標黃）③暱稱重複需人工指定（列底標紅）。這三種不是例外而是常態，UI 必須正面處理。

**⑧ 訂單明細**：新增「訂單來源」區塊，完整呈現**社群 → 記事本貼文 → 留言原文 → 訂單**的追溯鏈（對應 `LINE_open_chat_id` → `LINE_note_card_id` → `LINE_note_comment_id`），含留言原文卡片（留言者暱稱＋留言時間）與匯入批次編號。爭議回查時這條鏈是唯一依據。

### 踩坑（新增）
- **auto-layout 儲存格 `resize(w,16)` 會把高度鎖成 FIXED，多行內容被裁掉只顯示第一行**（⑥ 表格三行只看到一行）→ resize 後補 `layoutSizingVertical="HUG"`；一次修 28 個 cell 後卡片高度 194→299。**凡是 resize 過的 auto-layout 容器都要回頭確認高度模式**
- 絕對定位的註記區塊會蓋住表單（④ 初版）→ 用 `col.y+col.height` 算出下緣再定位，並 read-back 驗證 `overflow` 布林值

---

## 2026-09-21 — LINE 社群（OpenChat）支援：新增三張改版稿（新檔案 -OP-LINE-open-chat-1）

### 需求（Willie）
在 OP 產品上新增三處「LINE 社群」支援，產出放**另一個 Figma 檔**：`lHnqOlIiZtH98ub5zWT2JD`（-OP-LINE-open-chat-1），非本專案慣用的老地方檔。
① 團別綁定新增「LINE 社群」選項 ② 訂單類別新增同選項 ③ 新增「LINE 綁定」（原本只有 FB 綁定）。

### 關鍵發現：需求名稱與實際畫面對不上，靠目標檔裡的截圖才定位到

先派兩個 agent 讀 `figma-mcp-op` 與 `feebee-line-plus1-teardown`，結果**本 repo 查無「訂單類別」與「FB 綁定」**（grep `類別`/`category`/`訂單來源`/`分類` 零命中；「綁定」只出現 1 次且是會員列表的篩選值）。side note：側欄全功能選單 22 項清單裡也沒有任何綁定入口。

真正的答案在目標檔自己貼的截圖裡（`1:183`/`46:447`/`1:185`/`1:143`/`1:144`）：

- **「FB 綁定」＝ 方案管理 → 渠道管理**。卡片文案原文：「OP 社群銷售渠道支援 FB社團、FB粉專、IG、LINE群組」
- **新增渠道頁**（`渠道管理/新增渠道`）有頁籤：社群平台／賣場／一頁式商店／團購+1；「渠道類型」radio 現有三個：Facebook 社團、Facebook 粉專、LINE 群組 → **要加第四個 LINE 社群**
- **「團別綁定」＝ 開團管理/新增團別 的「渠道選擇」下拉**，選項格式 `[FB 社團] BuyBuyBuy`、`[Line 群組] OP test`，資料來源是渠道管理裡已綁定的渠道
- **「訂單類別」＝ 開團管理列表的「開團種類」欄**（值：FB 社團 po 文／FB 社團直播／團購+1／Line 群組／FB 粉專 po 文）

**結論：這三件事其實是同一個新渠道類型在不同畫面的投影**，源頭是渠道管理。教訓是需求用語與系統用語不一致時，不要憑名稱猜 node，找使用者手上的截圖最快。

### 機制定案：外包人工讀記事本 ＋ API 寫入（非 selfbot）

Willie 更新：公司派人（外包，Ashwini 團隊）用一般 LINE 帳號加入店家 OpenChat，人工看記事本 +1 留言，整理後 **API 打進 OP DB**。目標檔的 Others research 區有會議紀錄佐證：GCP Linux VM、**單一 LINE 帳號加入多個 merchant 的 OpenChat**、法務評估為低風險。

這繞開了 teardown repo 研究出的 selfbot 刑事曝險（Lawsnote 案後的妨害電腦使用罪章），也與該 repo「MVP 不做社群 selfbot 本體與養號層」的決策一致。Willie 明示**準確度由外包負責，不需在 UI 處理**。

DB schema（Willie 提供）四層：`store_id → LINE_bind_id` ／ `store_id → LINE_open_chat_id(open_chat_url) → LINE_note_card_id(note_card_name, product_content) → LINE_note_comment_id(note_comment_content, comment_member)`。其中 `comment_member` 即社群匿名暱稱，`LINE_bind_id` 對應渠道管理的「渠道 id」。

### 產出（皆在 `lHnqOlIiZtH98ub5zWT2JD`，Page 1，x=2330）

| 稿 | Node ID | y | 尺寸 |
|---|---|---|---|
| ① 新增渠道 — 加入 LINE 社群 | `268:265` | 33000 | 1440×808 |
| ② 渠道管理列表 — 新增 LINE 社群 | `270:265` | 34100 | 1440×872 |
| ③ 新增團別 — 渠道選擇加入 LINE 社群 | `271:265` | 35300 | 1440×725 |

①的綁定卡片依目標檔 Register stage 流程設計成三步驟：加入收單帳號 → 貼社群邀請連結 → 身分驗證（**A 驗證碼加在社群名稱末端** ／ **B 客服人工審核**，B 即現行 FB 社團作法）。並加匿名暱稱的警示橫幅。

②列表新增第 6 列 LINE 社群、額度改 5/6。③下拉新增 `[LINE 社群] 寵物團購交流區`，並讓「銷售模式」在選社群時固定為「記事本 +1」。

### 踩坑
- **`createFrame()` 的子節點不能設 `layoutSizingHorizontal="FILL"`** → root 一律改用 `figma.createAutoLayout()` 再 `resize()` 定寬。錯誤訊息是 `FILL can only be set on children of auto-layout frames`，但 stack trace 指的行號是子節點那行，容易誤判
- 目標檔是 FigJam 風格板（`shape-with-text`/`connector`/`section`），但 URL 是 `/design/`，設計節點可正常建立
- `⚙` 字元在 Inter 下不渲染（變空按鈕）——再次印證守則「icon 不要用 unicode 字元」

### 待確認
「訂單類別」若實指訂單管理頁的獨立篩選維度（而非開團種類），需另補一稿。目前三稿涵蓋的是「同一個渠道類型貫穿新增渠道 → 渠道列表 → 團別綁定」這條主線。

---

## 2026-07-30（續8）— 建立 SKILLS.md 集中 skill 紀錄區域

### 需求（Willie）
檢查專案有沒有 skill.md 區域；沒有的話新增一個，集中專案的 skill 紀錄，方便有空時回顧歷來累積的 skill 與內容。

### 現況盤點
- repo 已有 `skills/op-style/SKILL.md`（skill 本體副本，與 `~/.claude/skills/` 正本 diff 確認同步）
- 但**沒有**集中的索引/紀錄區——skill 內容散在 SKILL.md（19 條守則）、README（踩坑摘要）、HISTORY（案發現場），無法一眼回顧累積脈絡

### 產出
新增 **`SKILLS.md`**（repo 根目錄）作為 skill 紀錄總覽：
1. **Skill 索引表**：目前唯一 skill `op-style`（2026-07-07 建）的正本/副本位置、同步規則（改動後兩邊 diff）
2. **內容地圖**：SKILL.md 九大區塊導覽（色票/元件/RWD/守則等）
3. **守則累積年表**：19 條守則按日期回顧（07-03 起點六條 → 07-07 建檔 → 07-08~15 擷取管線 → 07-23/28/29/30 各批踩坑），每條一行摘要
4. 維護規則：新增/修改 skill 或守則後回來更新此檔

README 開頭加入 SKILLS.md 入口連結。

---

## 2026-07-30（續7）— 會員列表行動按鈕疊畫清除（原生 icon 一直都在）

### 問題（Willie 回報）
會員列表右側垃圾桶按鈕破圖（我畫的白色蓋＋桶身跟原生 icon 交疊）。

### 根源（與續6同類錯、第二次踩）
齒輪/垃圾桶/重整按鈕**原本就有原生 icon**——VECTOR 藏在 `Icon:margin > Icon > Vector` 三層裡。續3 畫 icon 前的「空按鈕」判定只列舉 TEXT/RECTANGLE/ELLIPSE 型別、**漏了 VECTOR** → 誤判為空、疊畫了 84 個幾何圖形（MCP TEST 56＋OP_all 28）。

### 修復
掃三個會員列表 frame：按鈕含原生 VECTOR 者，刪除我加的直系 RECTANGLE/ELLIPSE/POLYGON——移除數正好 84＝當初畫的全部，即**整批疊畫皆多餘**，原生樣式完整恢復（截圖驗證：齒輪⚙／垃圾桶🗑 原樣）。

### 教訓（更新 skill 守則 #18①）
「已存在」判定不要用列舉型別白名單——查任何子孫節點＋IMAGE fill，最保險用 absoluteRenderBounds 判斷有無渲染內容；動手畫之前先放大截圖目視一眼。

---

## 2026-07-30（續6）— 側欄 icon 疊圖去重＋全球供貨 icon 補齊

### 問題（Willie 回報）
/group/new/setup 側欄 icon 破圖重複交疊（營運中心兩顆 chart 疊在一起）；且該頁有現成「全球供貨」icon 可以套用到全部稿。

### 根源
next-gen 擷取稿的**原生側欄 icon 是 48×48 Container 自身的 IMAGE 填充（點陣圖、0 子節點）**——續4 補 icon 時的「已有 icon」偵測只查子節點向量／尺寸 ≤45px，兩個條件都漏掉這種容器 → 在已有 icon 的頁面疊加了重複的 MF icon。

### 修復
- 偵測改為「Container 36-64px 且自身 fills 含 IMAGE」＝原生 icon → 與我的 MF icon 相交就刪我的：**OP_all 去重 35 顆、MCP TEST 去重 4 顆**（member edit/list clone 也中）
- **全球供貨 icon**：clone 自 `17446:578`（/group/new/setup 原生手指 icon，IMAGE fill），rescale 34px 補到所有沒有 icon 的 全球供貨 項目：**OP_all 8 顆、MCP TEST 12 顆**；已有原生 icon 的 next-gen 頁自動跳過

### 教訓
「已有 icon」判定要同時查：子節點向量／自身 IMAGE fill／較大尺寸容器（36-64px）。偵測不完備的批次操作會在有原生內容的頁面產生疊加。

---

## 2026-07-30（續5）— 側欄 icon 跑版修復（clone INSTANCE 的 resize 陷阱）

### 問題（Willie 回報）
開團管理 icon 爆大（60px+）壓到文字，大小不一沒對齊。

### 根源
`clone()` 出來的 **INSTANCE 用 `resize(28,28)` 只縮外框，內部向量不跟著縮**（子節點 constraints 非 SCALE 時），渲染時溢出成 64px；`createInstance()` 的 COMPONENT 則正常。只有「開團管理」（icon/MF/Grp/act）中招——其他 INSTANCE 來源（庫存/貼文/渠道）constraints 是 SCALE 沒事。

### 修復
偵測 `absoluteRenderBounds > 34px` 的 28px icon → `resize(64,64)` 恢復一致 → **`rescale(28/64)`**（連子節點一起縮）→ 還原 x/y。MCP TEST 修 16 顆、OP_all 修 43 顆，共 59 顆。

### 教訓（記入 skill）
縮放 clone 的 INSTANCE/複合節點一律用 `rescale()`，不要用 `resize()`；縮完用 `absoluteRenderBounds` 驗尺寸。

---

## 2026-07-30（續4）— 側欄 icon 全區補齊（MainFunction-icon 圖庫）

### 需求
Willie 指出 StyleGuideLine 有「MainFunction-icon」區（`5834:11893`）含全部側欄 icon，要求補上擷取稿缺失的側欄 icon，功能對應參考網頁原版。

### 做法
1. 圖庫是扁平結構（icon 元件與 label 文字分開）→ **幾何配對**（label 正上方 90px 內同 x 的 icon）建 21 組對照；名稱可疑處（訊息中心/一站貼文）用**深色底臨時對照表截圖目視驗證**——結果幾何配對全對、元件命名反而有誤導性（post=訊息中心、msg1=一站貼文）
2. 側欄別名對應：營運中心→商店統計、紅利點數→紅利設定、賣場管理→賣場設定、一站發文→一站貼文；全球供貨/方案管理圖庫無 icon 維持無圖
3. COMPONENT 用 `createInstance()`（保持元件連結）、INSTANCE/GROUP 用 `clone()`；28×28 置 label 上方 8px、nav 置中；只補 frame 可視範圍內項目；已有 icon（next-gen 佔位圖）處跳過

### 產出
- MCP TEST 16 frames：151 顆
- OP_all 43 frames：430 顆
共 581 顆側欄 icon，與正式站側欄一致。

---

## 2026-07-30（續3）— 彩色按鈕文字被推出鈕外＋icon 按鈕全滅：全區修復

### 問題（Willie 回報）與根源
訂單管理的清空/查詢等彩色按鈕沒有字。根源兩層：
1. **按鈕文字開頭殘留 icon 佔位的 ~21 個空白**（原 FontAwesome/Glyphicons icon 位置），把「清空」「查詢」推出按鈕右側
2. 這些文字含 **Glyphicons Halflings** 字型 segment，載不進 Figma、無法直接改字 → 策略改為**刪舊 text、Open Sans 重建 label 置中**

### 修復範圍
- **MCP TEST**：訂單 5 個 frame（現況/A/B/混合/D）清空+查詢 ×10
- **OP_all**：清空/查詢＋同病的「如何成立訂單」「一頁式商店教學」「匯出產品」共 5 顆
- **純 icon 按鈕畫回**（會員列表 3 個 frame）：垃圾桶 ×18、齒輪 ×21、重整 ×3（白色向量：圈+點/蓋+桶/圈+三角）
- 其餘頁面 icon-only 按鈕清單（group/list 21、post-management 7、subscription 8、one-page-shop 8）非 FBB-11100 範圍暫留色塊，記錄待需要時處理

### 已記入 skill
守則 #12 補症狀④（佔位空白推字＋Glyphicons 不可載→刪舊重建）與⑤（icon 按鈕向量畫回）。

---

## 2026-07-30（續2）— 自訂會員名稱字數規則全站統一

### 需求
Willie 指出發票/訂單/會員列表的自訂名稱吃同一個資料庫欄位，字數限制不能一頁一套（訂單 7 中文、發票 16 中文），要全站統一。

### 統一規則（已寫入所有相關註記卡）
**上限 16 中文字（32 半形字元），由輸入端（會員編輯頁）強制；顯示端超出欄寬自動折行，窄欄（訂單列表 120px）7 字內單行是欄寬顯示特性、非限制，逾兩行截斷加「…」。**

### 更新範圍（11 張註記）
訂單改版B/混合/改版D、發票改版B×2/改版C/混合、訂單編輯改版、會員列表改版（並補回被誤刪的示範行）、會員編輯改版（輸入端註記加上限）。Willie 自建的 P2 備註（`17648:2431`，link 到會員編輯的想法）未動。

### Section 現況同步（Willie 在 Figma 的整理）
- **改版C 訂單管理 `17631:2181` 已刪**（方向收斂到改版D）；混合訂單移至 y=4400、改版D 移至 y=5892
- 原「改版 電子發票」位置（3400,1902）維持為改版B 副本 `17648:2434`

### 踩坑
批次改註記時用關鍵字過濾舊字數行，把會員列表的「示範」行也吃掉了（該行含「逾限截斷」關鍵字）→ 逐行過濾要注意示範行與規則行共用詞彙，改完必 read-back 驗證。

---

## 2026-07-30（續）— 改版訂單編輯：三卡等高

Willie 要求付款資訊、取貨/出貨資訊兩卡拉到與訂單資訊卡同高（留白無妨）。
付款 Section `17670:1861` 298→343、取貨 Section `17670:1871` 314→343（先 `primaryAxisSizingMode="FIXED"` 再 resize，否則 auto-layout 會彈回）。

---

## 2026-07-30 — 改版訂單編輯：檢視訂單明細與上方卡片間距修復

Willie 回報：插入「自訂會員名稱」列後，檢視訂單明細與上方卡片的緩衝間距不見了（現況 36px → 改版 -9px 重疊）。
根源：訂單資訊卡（Section）長高 45px，但**卡片列容器（Container:margin，VERTICAL）高度沒跟著長**——卡片溢出容器、下方 flow 沒被推開。HUG 祖先鏈當時只走 card 的直系鏈，漏了這個「兄弟層」容器。
修復：卡片列容器 resize +45 → flow 自動把明細/備註推下去，間距回復 36px；frame 高度同步 +45（1381）。
教訓：**插列造成卡片長高時，除了 HUG 直系祖先，還要驗證「卡片列容器」是否包住新高度**——量測下游區塊的實際間距對照現況稿最可靠。

---

## 2026-07-29（續4）— 訂單編輯頁 tab 跑版/圓圈 icon/222 跑位＋OP_all 全站掃描

### 問題（Willie 回報）與根源
1. **取貨資訊卡「出貨資訊」tab 壓到表單**：擷取把兩個 tab 直向堆疊（出貨資訊 y=237 疊在收件人姓名上）→ 移回取貨資訊右側同列（兩 frame）
2. **下方圓圈沒 icon**：圓圈裡其實有 FontAwesome 字元（卡車 F0D1/鈔票 F0D6/禮物 F06B/$ F155）但變隱形豆腐 → 刪 PUA、向量畫回（$ 用 Open Sans Bold 文字、卡車/鈔票/禮物用白色形狀組合），現況+改版共 14 圓圈
3. **紅色 222 嵌進橘圈**：數值文字錨著遺失的 icon 跑位 → 歸位到 應付金額/訂單金額 label 下方。踩坑：第一次移動沒生效——auto-layout 子節點要先 `layoutPositioning="ABSOLUTE"` 否則 x 賦值被靜默忽略
4. **登入流程補充**（Willie）：FB 登入成功後有「請選擇要登入的商城」畫面，選第一個 **buydogcat** 再按登入 → 已寫入 ensure_logged_in 自動處理＋skill 守則 #13

### OP_all 全站掃描（46 frames）
- 剝除 Dropdown 殘留 IMAGE fill **47 個**（馬賽克根源，next-gen 頁）
- 補下拉文字 **15 個**（有依據的頁面：訂單管理 6、會員列表 6（請選擇會員等級白字）、會員編輯 3）
- **43 個空下拉分佈在 22 個 frame 值未知待補**（announcement/group/message-center/one-page-shop/post-management/subscription/hidden 金流/stocks/coupons/config/refund）——需逐頁開正式站讀 select 值，待 Willie 指示是否全補

---

## 2026-07-29（續3）— 藍底下拉黑字＋左緣馬賽克：根源修復

### 問題（Willie 回報）
「請選擇會員等級」下拉：字是黑色（應為白字）、左緣有馬賽克色塊。

### 根源
1. **字色**：上輪補字時用了深灰——用 playwright 讀正式站 `getComputedStyle` 確認：filter 白底下拉=深灰 #495057（正確不動）、藍底 #70A5BE 下拉=**白字**（已改白，含 caret）
2. **馬賽克**：html-to-design 把原生 select 的背景箭頭圖以**壞掉的 CROP transform 塞進 Dropdown 的 fills**（SOLID 底色後多一個 IMAGE paint），渲染成左緣馬賽克。全區掃描：next-gen 頁共 **18 個** Dropdown 帶此殘留（會員列表×2 frame 各6、會員編輯×2 frame 各3），`fills.filter(f => f.type !== "IMAGE")` 全部剝除；舊版 admin 頁無此問題

### 已記入 skill
守則 #12 補充：表單控件體檢除補字/畫 caret 外，必剝 Dropdown fills 的 IMAGE paint；顏色不確定用 getComputedStyle 讀實況。

---

## 2026-07-29（續2）— 全區表單控件體檢：修復 61 個空下拉＋按鈕對齊（系統性擷取漏洞）

### 背景
Willie 發現會員列表右下角「請選擇會員等級」下拉沒有字、「發送紅利點數」按鈕文字歪掉、上方 filter 區文字全沒出現，要求清查 FBB-11100 全部頁面並把此類漏洞寫入 op-style skill。

### 根因（系統性，非個案）
**html-to-design 擷取會遺失原生 `<select>` 的選中文字**：Dropdown frame 進 Figma 後變 0 子節點空框；FontAwesome 圖示（caret/sort）以私有區字符（0xE000-0xF8FF）殘留成豆腐字；next-gen 頁文字字型被替換成 Arimo（會員列表 122 處），按鈕 icon/文字基線錯位。全區清查：**16 個 frame、61 個空下拉、176 個亂碼字符**。

### 修復（分四批，值皆有依據）
| 頁面 | frame 數 | 下拉值 | 依據 |
|---|---|---|---|
| 會員列表 現況+改版 | 2×6 | 會員級別/各年度訂單/篩選綁定/會員標籤/20筆/請選擇會員等級 | Willie 螢幕截圖 |
| 訂單編輯 現況+改版 | 2×5 | 待確認訂單/請選擇付款方式/台灣/縣市/鄉鎮市區 | Willie 螢幕截圖 |
| 訂單管理 ×5（現況/A/B/混合/D） | 5×6 | 所有團別/所有訂單/所有繳費方式/所有取貨方式/不限制是否含賣場商品/20 筆 | capture_debug_97ebc037.png 實況 |
| 會員編輯 現況+改版 | 2×3 | 台灣/縣市/鄉鎮市區（聯絡地址三連選） | 稿內 label 推斷＋訂單編輯同 pattern |

作法：文字 Open Sans/Arimo 14px #434C4C＋`createPolygon()` 畫三角 caret（單箭頭=舊版 admin、雙箭頭=next-gen）——**不用 ▼ 字元**（FontAwesome 進不了 Figma）。發送紅利點數按鈕 icon/文字重新置中。表頭排序符號的豆腐字暫留（視覺近似 ⇅，量大且無礙判讀）。

### 待確認
- section 裡發現 `17648:2434`「改版B 電子發票」副本佔了原「改版 電子發票 `17596:2645`」的位置（3400,1902），且 17596:2645 已不存在——疑似 Willie 在 Figma 手動刪原版、複製改版B 過去；README 索引已同步，若非刻意請告知
- 正式站舊版 admin session 於本輪已再度過期（probe 被導去 admin-login），下次擷取記得先驗 session

### 已記入 skill
守則 #12「擷取稿必做表單控件體檢」：掃 `Dropdown && children.length===0`、對照 debug 截圖補值、polygon 畫 caret、檢查按鈕置中；值不確定就 playwright 讀正式站 `select.selectedOptions`。

---

## 2026-07-29（續）— 訂單編輯頁＋會員列表頁改版稿

### 需求
Willie 指定：(1) 訂單編輯頁左上「訂單資訊」卡也要加自訂會員名稱欄位；(2) 會員列表的會員資訊欄加自訂名稱藍底標籤。兩者都做成改版稿放在各自現況稿正下方（y=1902，與其他改版列對齊）。

### 產出
- **改版 訂單編輯 `17670:1792`**（x=5040 y=1902）：clone FB暱稱列插入「自訂會員名稱」列 `17671:1792`（label＋輸入框，值 Conda Ra #A102，主色 1.5px 框標示）；整頁在同一 VERTICAL flow，HUG 後下方區塊自動下移，frame 加高 50；註記 `17671:1797` 在右側付款資訊卡空白區
- **改版 會員列表 `17671:1800`**（x=6640 y=1902）：藍底 #70A5BE 標籤放在「FB 暱稱」**同行右側**（Conda Ra #A102＋鍾芸華→芸姐 #C077，2 有 5 無混合示範）；註記 `17671:2438`

### 踩坑
會員列表每列卡片會裁切下緣、列高成長不會傳遞（cell 是 NONE 定位）→ 標籤放「資訊區塊最下方」會被切掉。**解法：改行內置放（FB 暱稱行右側空白處）**，不動列高，視覺也更接近真實 DOM 的 inline 呈現。

---

## 2026-07-29 — FBB-11100 新增兩張現況底稿：訂單編輯頁＋會員列表頁

### 背景
Willie 指出 FBB-11100 也會動到「訂單編輯頁」（/admin/group/order/:id/edit）與「會員列表頁」（/next-gen/admin/member/list，對應需求範圍②會員搜尋涵蓋），要求擷取進 MCP TEST 的 FBB-11100 區。

### 產出（section 寬度擴至 8300，第一列右側）
- **現況 /admin/group/order/:id/edit `17660:1455`**（x=5040, y=120, 1440×1286）：訂單 2607271637505993 編輯頁，含訂單資訊（FB暱稱欄）/付款/取貨/訂單明細/備註
- **現況 /next-gen/admin/member/list `17661:1455`**（x=6640, y=120, 1440×1429）：會員列表 7 筆（含 Conda Ra），會員資訊欄含中文姓名/FB暱稱/FB ID/LINE暱稱/IG暱稱——自訂會員名稱欄位/搜尋的改版基準
- captures_map.json 補兩筆（section 記 FBB-11100 `17593:1792`）

### 踩坑（換機後遺症＋流程確認）
- **轉移新機後擷取環境要重建**：repo .venv 還在但 playwright Chromium 執行檔在 ~/Library/Caches/ms-playwright 沒跟著轉移 → `.venv/bin/playwright install chromium`
- **FB session 全過期：第一批擷取抓到 404 但 submit 照樣 200**（印證守則：成功訊號不可信）——兩個 capture ID 直接作廢（已 submit 不能重用），跑 login 模式讓 Willie 重登後換新 ID 重抓成功
- **擷取前必看 assets/capture_debug_*.png**，兩張都要驗證關鍵文字（訂單編號/會員列表 tab）才算數
- capture 落點：generate_figma_design 未指定 nodeId 時這次落在 Jira-CARD 頁頂層（非新 page），事後 appendChild 進 section 歸位
- member list 的 sticky 底部工具列被擷取在 y=830（viewport 底）而非整頁底 → 移到 frame 底部 y=1359

---

## 2026-07-28 — 電子發票稿補上真實資料樣態＋改版B（列表顯示自訂會員名稱）

### 背景
先前擷取的 `/admin/order-invoices` 是空值狀態（總共0筆、表格只有表頭）。Willie 拿到同事有發票資料的畫面截圖，要求：(1) 把有資料的樣態更新到 OP_all 與 MCP TEST 的現況稿；(2) FBB-11100 區在原改版稿之外，下方新增一版「列表顯示自訂會員名稱」。

### 產出
- **現況稿 `17593:2646`（MCP TEST）就地改造**：篩選列補上下拉值（所有團別/全部類型/台灣/全部狀態/繳費方式/20筆＋▾）、筆數改「第 0 - 20 筆( 總共8961筆 )」、表格加 3 筆待開立資料列（Rows `17627:1792`，依同事截圖：陳雅玲/柯芳芳/王雅玲，$998/$998/$1,050，未開立，發票資訊五行）
- **OP_all 原稿汰換**：舊空值稿 `17542:89` 刪除，改版後現況稿 clone 回原位（section `17534:1455`「40 舊版 admin」x=40,y=8037）→ 新 node **`17627:1850`**，captures_map.json 已同步
- **改版B 電子發票 `17628:1792`**（FBB-11100 section 第三列 x=3400,y=3345，與改版B訂單管理同列）：clone 有資料現況稿，三列訂購/收件人姓名下方加「自訂會員名稱」米黃標籤（#FBF8E5，值：雅玲姐/芳芳/小王，**示意值非真實資料**）；註記 callout `17628:2178` 移至表格下方空白區（y=838）

### 資料來源與示意值聲明
表格前兩列完全依同事截圖；第三列（王雅玲）截圖被裁切，中文名/Email（someone@example.com）為补齊的示意值；三個自訂會員名稱也是示意值。動作欄同事截圖未拍到，維持空白待補。

### 技術脈絡（沿用/新增）
- 擷取稿字型是 **Open Sans**（表頭 Bold 13、內文 Regular 13、灰 #767676），非 Inter——現況稿改造沿用 Open Sans 保持一致；改版註記用 Inter（設計稿標註慣例）
- 表格上層容器是一串 VERTICAL auto-layout：加列後對祖先鏈設 `layoutSizingVertical="HUG"`，白卡即自動長高包住資料列
- 訂單編號 16 碼在 120px 欄放不下 → 該欄字級降 12、padding 縮 4
- **新踩坑：對 clone 出的 frame 內新建節點，回傳的 node ID 可能錯位**（本次 created[] 回傳的「註記」ID 實際指向第一列標籤，導致誤移節點）→ 對 clone 內容做後續操作前，用 `findAll(name)` 重新驗證節點身分，不要輕信前一步回傳的 ID

### 下一步
- [ ] 動作欄按鈕樣式（同事截圖未拍到，待 Willie 提供）
- [ ] 自訂會員名稱實際顯示格式待 Jira 單確認（目前為米黃標籤示意）

---

## 2026-07-28（續2）— 改版D：取消獨立欄位，暱稱併入訂購/收件人欄

### 需求
Willie 決定訂單列表**取消「自訂會員名稱」獨立欄位**，改用發票的處理方式：暱稱以 #70A5BE 藍標籤直接放在訂購/收件人姓名下方。另要求：hover 提示「此為自定義會員暱稱」、同畫面混排有/無暱稱、給字數建議、示範最短與最長名稱呈現。

### 產出
**改版D 訂單管理 `17635:1792`**（x=1760, y=7000，section 擴至 8600，frame 高 1388）：
- 底稿 clone 自「現況訂單稿」`17610:4378`（乾淨無插欄），非改版B/C——避免拆欄還原的複雜工
- 5 列（列高 90→110 給標籤空間）：Conda Ra（標籤 Conda Ra #A102＋hover 模擬）／Yaling Chen（無）／Fang Ko（標籤「芳」＝最短示範）／Mei Lin（無）／Chih Hao（標籤「張志豪大哥-團購常客 #B033」＝最長示範，折 2 行）
- hover 模擬：深灰 tooltip `17639:1792`（#35393F、陰影）＋向量游標 `17639:1794` 錨在第一列標籤右下
- 標籤文字超過 84px 自動折行（textAutoResize=HEIGHT＋固定寬）
- 註記 `17639:1795` 含字數建議：**7 中文字（14 半形）內單行最佳（欄寬 120px 實算：84px 可用 ÷ 12px 字級）；上限 16 中文字、逾限截斷加「…」**

### 沿用坑
Footer 工具列照例 ABSOLUTE 手動下移（+460）；「顯示/共 N 筆」regex 改 5 筆。

---

## 2026-07-28（續）— 改版C（藍底 #70A5BE 統一視覺）＋混合樣態版

### 需求
Willie 看了改版B後要求：(1) 暱稱標籤底色 #FBF8E5 → #70A5BE 試試，新增版本放下方、原版不動；(2) 訂單列表與發票列表視覺統一，讓 USER 一眼認出是店家額外編輯的暱稱；(3) 再做一版多筆訂單/發票、部分有暱稱部分沒有的混合情境。

### 產出（FBB-11100 section 高度擴至 7000）
- **改版C 電子發票 `17631:1792`**（x=3400, y=4400）：clone 改版B，三個暱稱標籤改藍底 #70A5BE 白字
- **改版C 訂單管理 `17631:2181`**（x=1760, y=4400）：clone 改版B，表頭「自訂會員名稱」藍底白字；資料格取消整格米黃底，值改為與發票同款藍底標籤（原文字隱藏保留）→ 兩列表的暱稱視覺完全一致
- **混合樣態 電子發票 `17632:1792`**（x=3400, y=5600，frame 加高至 1240）：6 筆——陳雅玲(雅玲姐)/柯芳芳(無)/王雅玲(小王)/Conda Ra(Conda Ra #A102，對應真實測試訂單 2607271637505993)/林美美(無)/張志豪(豪哥 #B033)
- **混合樣態 訂單管理 `17633:1792`**（x=1760, y=5600，frame 加高至 1288）：Table Body 複製 5 列（同批會員、3 有暱稱 2 無），訂單明細連結藍字用 setRangeFills 保留；「顯示/共 N 筆」同步改 5 筆

### 踩坑
- **訂單擷取稿的底部工具列（列印訂單/匯出資料 Footer）在 VERTICAL 流裡但表格長高後不跟著位移**（蓋住第三列）→ 對 Footer:margin 設 `layoutPositioning="ABSOLUTE"` 手動 y+360；日後對訂單稿加列都要記得移 Footer
- 新增列後除了 HUG 祖先鏈，還要檢查**絕對定位的兄弟元素**（footer、浮動工具列）是否需要同步位移

### 示意值聲明
混合版新增的林美美/張志豪/美美/志豪、Email、訂單編號皆為示意；Conda Ra 列對應 7/28 真實測試訂單。

---

## 2026-07-26 — FBB-11100 工作區建立（MCP TEST 頁）

### 背景
Willie 有新專案要改三個後台頁面（改什麼待議，之後給規格）：會員編輯 `/next-gen/admin/member/:id/edit`、訂單列表 `/admin/orders`、發票管理 `/admin/order-invoices`。先在 MCP TEST 頁建立獨立工作區，從 OP_all 複製現況稿作為修改底稿（原擷取稿保留不動，供對照）。

### 產出
MCP TEST 頁新增 Section **「FBB-11100」**（`17593:1792`，位於 x=15300, y=100，避開既有內容 maxX≈14925）：

| 底稿 frame | node | 來源（OP_all） |
|---|---|---|
| /member/:id/edit | `17593:1793` | `17457:89` |
| /admin/orders（訂單管理） | `17593:2292` | `17535:89` |
| /admin/order-invoices（電子發票） | `17593:2646` | `17542:89` |

三稿橫排、間距 200、section 內距 120，截圖驗證通過。member edit 稿左側的展開版藍色導覽選單是原擷取稿自帶內容，非錯位。

### 新踩坑（記入 memory）
`get_metadata` 不帶 nodeId「列頁面」會漏頁（本次只回 Jira-CARD 一頁，實際四頁都在，疑似只列 desktop app 已載入頁面）→ 不要用列表判斷頁面存亡，直接用已記錄的 page id 存取。

### 下一步
- [ ] 等 Willie 給 FBB-11100 的修改規格（Jira 單內容）後，在此工作區上改稿

---

## 2026-07-28（續）— 改版B：訂單列表表格新增「自訂會員名稱」欄

### 需求
Willie 看了新擷取的訂單表格後指定：依 FBB-11100 需求在**列表表格本身**加自訂會員名稱欄，做成第二個版本變體放在改版A下方。

### 產出
- **改版B** `17611:1792`（FBB-11100 section 第三列 y=3345，section 高度擴至 4365）：clone 有訂單現況稿，表格插入「自訂會員名稱」欄——表頭 `17612:1797`＋資料格 `17612:1799`（米黃底 #FBF8E5 標示新欄，值 Conda Ra #A102 置中）
- 欄位插於訂購/收件人（x283-403）與訂單金額之間，寬 110；訂單金額/資訊欄右移、資訊欄縮 110px 讓位（表頭與資料列同步位移）
- 改版A（Modal 版）同步改名 `改版A /admin/orders — 手動新增訂單 Modal 帶出自訂名稱`
- 註記 callout `17612:1801`：欄位位置說明＋未設定留空＋可搜尋

### 新踩坑
- **擷取表格的表頭含 FontAwesome 圖示字型**（排序箭頭⇅）：clone 後編輯文字要 loadFontAsync 會炸「FontAwesome does not exist」→ 改 clone 純文字 cell（如「照片」表頭）再改字
- **Figma 節點取不存在的屬性會直接 throw**（不是回 undefined）：`k.findAllWithCriteria ? …` 這種 guard 沒用，要用 `"prop" in node` 或 type 判斷

---

## 2026-07-28 — 訂單管理頁重抓（有訂單狀態）＋三處同步更新

### 需求
Willie 在正式站建了一筆測試訂單（2607271637505993，Conda Ra，NT$222，待確認），要求 OP_all 與 MCP TEST 的訂單管理頁都更新為「有訂單」狀態，FBB-11100 改版稿一併換底。

### 過程（兩次失敗才成功，新踩坑見下）
1. 第一次擷取回空殼（0 文字節點）、第二次抓到 404 頁——debug 截圖（本次新增的工具功能）顯示 `/admin/orders` 回 **404「您所指定的頁面不存在」**：舊版 admin **未登入不導登入頁、直接回 404**，工具原本只擋 facebook.com URL 的檢查攔不到
2. 確認 .op-capture-profile 的 FB cookie 完全過期（上次登入 07-08），dashboard 也卡 FB OAuth → Willie 手動重新登入（login 模式）
3. 工具兩項補強：**擷取前 session 暖身**（先進 next-gen dashboard 觸發續期再抓）、**每頁擷取前存 debug 截圖**（assets/capture_debug_*.png）
4. 重抓成功（capture `97ebc037`）

### 產出
- **OP_all**：新稿 `17609:89` 進 40 舊版 admin section 原位、繼承原名，舊稿 `17535:89` 移除；captures_map.json 已同步
- **FBB-11100 現況稿**：`17610:4378`（取代 `17593:2292`）
- **FBB-11100 改版稿**：`17610:4807`（取代 `17596:2291`）；Modal `17599:1793` 與 backdrop 原節點搬移（re-parent 後需重設 `layoutPositioning="ABSOLUTE"`），示範資料改為對齊真實訂單（Conda Ra）

### 新踩坑（已記入 skill 守則 #11）
- 舊版 admin 未登入直接回 404（非導登入頁）→ 擷取結果可能是空殼或 404 頁而 submit 照樣 200；靠 debug 截圖驗證頁面狀態，勿只看 submit 成功
- 擷取空殼/404 而 capture 已 submit：**不 poll generate_figma_design 就不會進檔**；已 poll 進檔的直接刪 frame
- 瀏覽器視窗在 capture 執行中被手動關閉 → captureForDesign 可能已送出（ID 已消耗），再跑會 409；409 時先 poll 看是否其實已完成

---

## 2026-07-27（續）— FBB-11100 改版稿完成（自訂會員名稱）

### 需求（Willie 提供）
FB 登入會以現行 FB 名稱覆寫會員名稱（06/30 上版、為解決留言比對），店家手動改的暱稱（常加編號註記）重登被洗掉；中文姓名欄不能用（影響出貨資訊＋消費者可自改）。解法：新增獨立欄位「自訂會員名稱」，僅店家可編輯、FB 登入不覆寫。範圍：①會員編輯新增欄位 ②會員管理搜尋涵蓋 ③手動新增訂單帶出 ④電子發票可辨識。

### 產出（FBB-11100 section 下列，node 見 README）
- **說明卡** `17596:2955`：需求背景＋解法＋四點範圍（米黃底 banner 風格）
- **改版會員編輯** `17596:1792`：clone「FB暱稱」列插入「自訂會員名稱」（`17597:1792`），主色 1.5px 框標示新欄位＋棕紅註記「僅店家後台可編輯；FB 重新登入不覆寫」；HUG 由內而外修高度
- **改版訂單管理** `17596:2291`：疊「手動新增訂單」Modal（`17599:1793`，按 StyleGuideLine 彈窗規格：寬638/Inter Black 標題/#356F8F 分隔線/白描邊+#FF6883 按鈕）；選會員自動帶出自訂名稱（米黃底+主色框），未設定顯示 FB 暱稱
- **改版電子發票** `17596:2645`：會員搜尋 placeholder →「會員搜尋（含自訂會員名稱）」；訂購/收件人欄加顯示規則註記 callout（`17599:1821`）
- 範圍②（會員列表搜尋）不在三張底稿內，記在說明卡供 RD 參照

### 新踩坑
**擷取稿根 frame 是 VERTICAL auto-layout**：直接 appendChild 的 overlay（backdrop/Modal）會被排進垂直流擠到頁底、寬度被壓縮 → 對 overlay 節點設 `layoutPositioning = "ABSOLUTE"` 再定位。（已記入 skill 守則 #10）

---

## 2026-07-27 — 修正 FBB-11100 底稿被展開版選單遮擋 + 記入 skill

### 問題
Willie 回報訂單管理底稿被「全功能選單」藍色面板擋住。定位：全站擷取的 frame 預設 `clipsContent=false`，選單 overlay（912×900 Container）在擷取時被放在 frame 外負座標（orders/invoices 在 x=-1094，member edit 在 x=-2737, y=1566）。原稿在 OP_all 間距大看不出來；clone 到 FBB-11100 並排後溢出互相遮擋——**電子發票的選單層蓋住訂單管理稿**，訂單管理的蓋住會員編輯稿。

### 修正
對三張 clone frame 設 `clipsContent = true`（`17593:1793` / `17593:2292` / `17593:2646`）——非破壞性，選單層仍在檔案裡只是被裁切，截圖驗證三稿全部乾淨可見。

### 制度化
解法寫入 op-style skill 操作守則 #8（clone 擷取稿後先檢查負座標節點、用 clipsContent 而非刪節點），同場加記 #9（get_metadata 列頁面會漏頁）。skill 本機與 repo 副本已同步。

---

## 2026-07-15（續2）— Willie 回報「管理」按鈕內頁有漏 → 補抓團別統計分析

### 問題與定位
Willie 發現開團管理列表按「管理」進入的團別內頁沒抓全。實測三種團型（po文/直播/line群）的內頁籤：
- 商品貼文/直播商品/群組商品/設定/留言分析 → 先前已抓 ✅
- **統計分析 → 漏抓**：它是 JS 頁籤（無 href）且跳轉到**舊版 admin**（`/admin/group/statistics?group_id=`），三種團型都指向同一頁——爬蟲與選單掃描的雙重死角

### 補抓
- `/admin/group/statistics`（帶 group_id 脈絡）→ node `17550:89`，歸入 10 開團管理 section。OP_all 現況 **45 frames**

### 新發現（待決定）
統計分析頁本身有一組舊版 admin 的**團別範圍頁籤**：商品貼文｜訂單管理｜配貨管理｜統計分析｜退款專區——前四者為既有模板的「單團過濾」變體（orders/stocks/refund 已有全域版），是否也要補抓由 Willie 決定

### 教訓
JS 頁籤導航（非 <a href>）是爬蟲盲區；驗收「有沒有漏頁」要用**人工操作路徑**（按鈕/頁籤逐一點）對照，不能只靠連結圖

---

## 2026-07-15（續）— Wave 7：範圍外 9 頁補抓完成，全站 43+1 頁到齊

### 完成
- 新 section：40 舊版 admin（`17534:1455`）、50 外部系統（`17534:1456`）
- 8 個舊版 admin 頁全數擷取：orders/stocks/shop_product/coupons/config/config-payments/refund/order-invoices（node 17535–17542）
- 外部媒合系統 matching-system dashboard（`17543:89`）——首抓 **HTTP 413**（頁面有 892 張商品圖，payload 爆上限）→ 工具加 `blockImages` 選項（route 層 abort 圖片請求），版面/文字/樣式完整、圖片為佔位 → 成功
- 工具兩項強化：登入判斷放寬（支援舊版 admin 與外部域名，只擋 FB 登入流程）、job 支援 `selector` 與 `blockImages`

### 新踩坑
- **capture payload 有上限**：圖片極多的頁面 submit 回 413；解法是 route 攔截 abort 所有 image 請求再抓（結構保留、圖換佔位）

### 現況
OP_all 共 **44 個 frame**（34 next-gen + 選單展開版 dashboard + 8 舊版 admin + 1 外部系統），16 個分類 section。

---

## 2026-07-15 — OP_all 完整性檢查（Willie 要求核對有無漏頁）

### 檢查方法（三層）
1. **Figma vs 計畫**：captures_map.json 34 筆 vs OP_all 頁實際 frame → **34/34 全數在檔、有內容、歸位正確** ✅
2. **重爬 next-gen 站**：34 模板與已擷取完全一致（唯一差異是留言分析頁命名法不同，同一頁）→ 連結可達頁面 100% 覆蓋 ✅
3. **全功能選單比對**（關鍵）：發現散落 frame `17440:89` 是「儀表板＋全功能選單展開」畫面，直接從 Figma 圖層讀出選單全部文字，再用 Playwright 逐一點擊取得真實 URL

### 發現：9 個功能不在擷取範圍（爬蟲抓不到 JS 選單，且多為舊版 admin）
| 功能 | URL |
|---|---|
| 訂單管理 | /admin/orders |
| 配貨管理 | /admin/stocks |
| 賣場管理 | /admin/group/shop_product |
| 折扣活動 | /admin/coupons |
| 商店設定 | /admin/config |
| 金流串接 | /admin/config/payments |
| 退款專區 | /admin/refund |
| 電子發票 | /admin/order-invoices |
| 全球供貨 | 外部系統 matching-system.handsup.shop（網紅媒合）|

→ 8 個是舊版 admin（原任務範圍是 next-gen，故未含）；1 個是外部媒合系統。是否補抓待 Willie 決定（工具鏈現成，補抓即開 wave 7）。

### 附帶
- 散落 frame `17440:89` 改名「/store-dashboard（全功能選單展開）」歸入 00 營運中心 section——它是全站功能地圖的珍貴畫面
- 教訓：**爬蟲型 sitemap 會漏 JS 選單入口；「實際打開全選單的擷取畫面」是最好的覆蓋率對照組**

---

## 2026-07-08 — OP 正式站全站擷取 → Figma「OP_all」頁（34 頁完成）

### 需求

Willie 提出：把正式環境 OP 電商後台（admin.example.com/next-gen/admin）的全部頁面與功能擷取進 Figma 變成可編輯元件檔案，按樹狀分類排列到新 page「OP_all」；FB 登入、用本機瀏覽器抓取。

### 架構

`generate_figma_design`（Figma 官方 html-to-design）+ 本地 Playwright（tools/capture_to_figma.py）：
1. **login 模式**：持久化 profile（.op-capture-profile/，gitignored）開視窗讓 Willie 手動 FB 登入一次
2. **爬站**（tools/crawl_sitemap.py）：BFS 深度 2 掃出 97 條連結 → 數字 ID 正規化去重 → 34 個唯一頁面模板
3. **批次擷取**：每頁跟 Figma 要一次性 capture ID → Playwright 開頁注入 capture.js → captureForDesign 上傳 → 輪詢轉檔完成
4. **樹狀排列**：OP_all 頁建 14 個分類 Section，34 個 frame 改名為路徑 pattern、按分類直向堆疊

### 產出

- **OP_all** 頁（`17433:3664`）：34 頁正式站畫面，全部是可編輯 Figma 圖層（非截圖），涵蓋營運中心/公告/開團(7頁)/商品(2)/會員(3)/訊息中心(5)/一頁商店(4)/一站發文/方案(2)/帳號/付款/升級/密碼/隱藏金流(4)
- node 索引：captures_map.json（pattern → node → section）
- 工具：tools/capture_to_figma.py（login/nav/capture 三模式）、tools/crawl_sitemap.py

### 踩坑實錄（本次新增五個）

1. **平行 use_figma 呼叫斷線**（已知）；但 `generate_figma_design` 平行呼叫 OK
2. **capture ID 會過期**：放超過 ~1 小時 submit 回 410；要現生現用（本管線每波 6 頁、幾分鐘內用完）
3. **captureForDesign 的 promise 永不 resolve**（成功也一樣）：不能 await 它——正確做法是監聽 submit endpoint 回 200 當成功訊號 + Promise.race 逾時保險
4. **CSP 剝除只攔 document**：對每個請求做 route.fetch 往返會拖垮 SPA 載入（第一版卡死主因之一）
5. **OP session TTL 短**：過期自動導 FB OAuth；FB cookie 若在 profile 裡會自動續期，capture 腳本加了 OAuth 等待邏輯。另：pkill 殺瀏覽器不會存 session，要讓使用者正常關窗
6. **generate_figma_design 的 nodeId 指定 Section 無效**：capture 落在該 page 的頂層，需事後 appendChild 歸位

### 已知限制

- 每個 capture 是單一狀態快照（當下資料），彈窗/hover 等狀態不含
- 34 頁 = 模板去重後的代表頁（原始 97 連結多為同模板不同團 ID）
- 舊版 admin（非 next-gen 路徑）不在範圍內

---

## 2026-07-07（下午）— StyleGuideLine 頁更新：Style Update 2026-07 框架

### 需求

Willie 提出：更新 Figma 檔案裡的 StyleGuideLine 頁——因為 Jira-CARD 是最新的設計內容，要把 Jira-CARD 的各類元件風格彙整到 StyleGuideLine，並以 StyleGuideLine 的內容作為 OP style skill 的依據。

### 討論歷程

1. **盤點 StyleGuideLine 現況**：頁面已存在（`373:546`，617 節點），有舊版框架：BTN style `2377:5871`、pattern style-1~3、Color System `2377:6926`（黑條分區+色卡格式）
2. **關鍵發現**：舊版 Color System 是**藍/粉色系**（#356F8F 深藍家族、#FF6883 粉紅家族、#D6BB94 土黃家族）；Jira-CARD 最新設計已轉向**鮭橘 #EB8B6D 主色**——正是需要這次更新的原因
3. **決定不動舊內容**：新框架「Style Update 2026-07」放在頁面右側空位（x 7300），沿用舊版黑條分區的視覺語言，舊框架保留供歷史對照
4. **建置九個區塊**：Color Tokens（18 色含用途）、Typography（Inter 七級字階）、Buttons（SMS/Button 四 variants + pill + CTA）、Form Controls（Select/DateInput/Checkbox/Toggle/textarea）、Tabs & Navigation、Table（表頭+斑馬紋兩列）、Banner/Alert（兩種警示紅並列示範）、Radius & Spacing（2/4/6/8/99 圓角卡）、RWD 三斷點
5. **元件連動**：所有按鈕/表單/頁籤/導覽範例都是 MCP TEST 頁 SMS/* 元件的 instance（跨頁引用），改元件母版 style guide 會同步更新
6. **skill 更新**：op-style skill 改為指向 StyleGuideLine 的 `17421:2060` 作為正式視覺依據，並註明舊框架的藍/粉色系不要沿用

### 決策脈絡

| 決策 | 理由 |
|---|---|
| 新增框架而非改寫舊框架 | 舊框架非本次產出、可能有他人引用；新舊並存可對照色系演進 |
| 沿用黑條分區格式 | 與頁面既有視覺語言一致，團隊看習慣了 |
| 範例用 instance 而非重畫 | 與 MCP TEST 元件庫連動，單一事實來源 |
| 兩種警示紅並列示範 | #9E4B47（正式棕紅，全頁 148 處）與 #E25C5C（亮紅）用途不同，在橫幅範例裡各給一句實例 |

### 產出

- StyleGuideLine 頁「Style Update 2026-07」框架：`17421:2060`（1750×2669）
- 截圖：[assets/styleguideline-2026-07.png](assets/styleguideline-2026-07.png)
- skill 同步更新（本 repo [skills/op-style/SKILL.md](skills/op-style/SKILL.md) 與 `~/.claude/skills/` 生效版）

### 追加（同日稍晚）：位置修正 + Modal 區補齊

- **問題**：Willie 檢查 StyleGuideLine 回報「沒有更新新元件進去」——框架其實建好了，但放在頁面最右側空位（x=7300），視窗看不到 → **搬到舊 BTN style 框架正下方（x=-4850, y=3300）**，縮放整頁即可見。教訓：在多人使用的舊頁面加新內容，要放在既有內容的視覺動線上（正下方/正右方緊鄰處），不要放遠處空地
- **補缺**：發現「各類元件」漏了彈窗。Jira-CARD 的 NCC 聲明彈窗兩處皆為黑底線稿規格（非完稿），故彈窗完稿範式取自舊 StyleGuideLine 警告窗（黑標題列+米色標題字#D6BB94+pill按鈕 radius99），按鈕色由舊藍系（#70A5BE/#356F8F）更新為現行 token（負向灰#8D8D8D／正向#EB8B6D），新增第十區塊 Modal / Dialog（`17427:2096`）
- skill 補上彈窗規格與框架位置說明

### 追加二：彈窗改依 d_log_wring_ok_new 完稿（Willie 指定）

- Willie 指出彈窗應照 Jira-CARD 的 **`d_log_wring_ok_new`（`17121:1379`，638×339）**——這才是最新完稿，上一版取自舊警告窗+自行換色的版本作廢
- **取樣規格**：標題 16px **Inter Black** `#6C6C6C`＋右上✕；分隔線 `#356F8F` 2px；內文 14px `#404040`、連結/時間 `#0080FF`；按鈕等寬並排 gap22 高39 radius6——關閉=白底描邊 `#70A5BE`、確認=實心 `#FF6883` 白字
- **重要修正**：上一版註記「舊版藍系已淘汰」對彈窗是**錯的**——最新彈窗完稿仍沿用藍/粉色系（同舊 Color System），鮭橘只是表單/CTA 主色。skill 與 guide 已更正
- Modal 區改為完稿複刻（深色遮罩示意容器 `17431:2094`），色票區補 dialog-confirm `#FF6883`、link-blue `#0080FF` 兩張色卡
- 教訓：元件範式要以「完稿節點」為準，不要從結構相似的舊元件推測换色；找完稿時先用名稱搜尋（`d_log*`）而非只掃座標區域

---

## 2026-07-07 — 建立 op-style skill（風格規範固定化）

### 需求

Willie 提出：想建立 Figma style guide 的 Claude Code skill，讓之後的設計工作都跑一樣的風格；**僅限 OP 電商系統專案**，如果指明是別的產品就不套用。

### 討論歷程

1. **選型**：skill 放個人層級 `~/.claude/skills/op-style/SKILL.md`（Willie 的 session 都在家目錄跑，無固定專案資料夾）；「僅限 OP」靠 frontmatter description 的觸發/排除條件控制——描述寫明觸發情境（file key `YOUR_FIGMA_FILE_KEY`、提到 OP/MCP TEST/Jira-CARD、後台 UI），並明確寫 "Do NOT use for other products"
2. **補強資料**：對 Jira-CARD 做全頁掃描（8,586 節點），聚合 fills/strokes/字級/圓角頻率，比 07-03 只掃簡訊區域完整
3. **雜訊過濾**：Jira-CARD 混有大量規格標註，需排除標註色——紅箭頭 `#FF0000`（336 處 stroke）、桃紅 `#FF00D6`、綠 `#BFFF7F`、紫 `#630D8B`
4. **skill 內容**：色票 token 表（18 色）、字級階層、控制項規格、既有元件重用表（SMS/* 含 node ID 與 text prop）、RWD 三斷點慣例、操作守則（七條，含此檔案已知坑）

### 決策脈絡

| 決策 | 理由 |
|---|---|
| 個人 skill 而非 project skill | session 都在家目錄跑；範圍控制交給 description 觸發條件即可 |
| 全頁掃描而非沿用 07-03 區域取樣 | 區域取樣只覆蓋簡訊頁；全頁頻率統計能看出真正的主力 token（14px 字 1,055 處、radius 6 有 466 處） |
| 警示紅改列兩色 | 全頁文字 `#9E4B47`（棕紅，148 處）比 07-03 目測的 `#E25C5C` 更接近正式警示色，兩者並列標明用途 |
| 紫色系標記「未驗證」 | `#745BFF` 系出現 141 處但無法確認是 UI 還是標註，寫進 skill 提醒先問用戶 |
| skill 同步一份進 repo | 個人 skill 不在版控內；repo 留副本讓規範可追溯、可在其他機器還原 |

### 新發現（相對 07-03 的修正）

- 字級主力是 **14px**（07-03 稿多用 14，與全頁統計一致）；頁面大標 26px
- 圓角頻率：6 > 2 > 4 > 8；藥丸形 99
- Header 米色有兩個近似值 `#DDBE94`/`#D6BB94` 並存；側欄藍也有 `#70A5BE`/`#7CA3BB`/`#356F8F` 家族

### 產出

- `~/.claude/skills/op-style/SKILL.md`（生效中，下次 session 自動可用）
- repo 副本：[skills/op-style/SKILL.md](skills/op-style/SKILL.md)

---

## 2026-07-03 — 簡訊發送頁面 RWD 設計稿（初版完成）+ 建立本 repo

### 需求

Willie 提出：「根據 Jira-CARD 裡面的元件，幫我作一個簡訊發送頁面的 Figma 設計稿，也放在 MCP TEST 裡面。這是要給前端工程師的，請幫我也做好網頁 RWD 架構。」

延續先前 session（曾在 MCP TEST 頁畫過元件，該 session 未留記錄，本次已補存 Claude memory + 本 repo）。

### 討論歷程

1. **拿到兩個入口連結**：Jira-CARD `13731-734`、MCP TEST `17295-1455`（同一檔案 `YOUR_FIGMA_FILE_KEY`）
2. **探索 Jira-CARD**：發現它是整頁 2528 個子節點的工作稿（截圖+散落矩形/文字，無 auto-layout）。以關鍵字（簡訊/傳送對象/發送）掃描文字節點，定位出「發送簡訊」功能的新版 web 設計（x≈2600-4100）與手機版 iPhone 14 Pro frames（`13740:6515` 等）
3. **取得原稿視覺**：手機版 frame 截圖完整；web 版因表單元素是 page 層級 loose nodes，截 Group 只有 sidebar+header → 用臨時 slice 截區域解決（見踩坑 #3），拿到完整 web 版規格：頁籤列、剩餘點數橫幅、傳送對象/訂單日期/運送方式/訂單選擇、訂單列表表格、訊息內容+插入標籤、確認扣點送出 CTA
4. **色票與字型**：不目測截圖，直接從原稿節點取樣 fills/strokes/fontName —— 主色 `#EB8B6D`、標籤藍 `#4D76E2`、側欄 `#7CA3BB`、橫幅底 `#FBF8E5`、邊框 `#AEB5BC`、文字 `#757577`/`#35393F`；字型 Inter 16px（原稿即 Inter）
5. **元件先行**：先在 MCP TEST 建 7 組本地元件（Button×4 variants、Select、DateInput、Checkbox、Toggle、Tab×2、NavItem×2），全部掛 text component property，之後三張稿都用 instance 組裝
6. **Desktop 1440 逐段組裝**：wrapper→sidebar→header→內容（標題/頁籤/橫幅/表單/表格/CTA），每段一個 `use_figma` 呼叫，段段截圖驗證
7. **Tablet 768 = clone Desktop 改造**：刪側欄、header 下加橫向導覽列、padding 32→24，auto-layout 自動 reflow，一次到位
8. **Mobile 375 = clone Tablet 改造**：精簡 header、label 改欄位上方、控制項全寬、表格砍電話欄、CTA 全寬。這步踩到 layoutMode 翻轉的 FIXED 高度 bug（見踩坑 #4），前後修了四輪截圖驗證才全部收斂
9. **收尾**：三張稿上方加斷點標註 + RWD 規格卡（`17394:1795`），關鍵資訊存入 Claude memory
10. **建立本 repo**：確認 GitHub 上 26 個 repo 均無此專案 → 新建 private repo 保存記錄

### 決策脈絡

| 決策 | 理由 |
|---|---|
| 重繪而非搬移原稿 | 原稿是散落矩形無 auto-layout，搬過去對前端沒用；重繪成 auto-layout 稿改寬度會自動 reflow，可直接驗證斷點行為 |
| 色票從節點取樣而非看截圖 | 截圖有壓縮色差；`fills` 取樣拿到的是精確值 |
| 元件化先行（7 組 SMS/* components） | 三張稿共用同一批 instance，之後改元件一處全稿同步；這也是 Figma 設計系統的正確做法 |
| Tablet/Mobile 用 clone 改造而非重建 | 省一半以上呼叫數，且保證三稿內容一致（同 instance 覆寫） |
| 表格 Mobile 砍「電話號碼」欄 | 對照原稿手機版即是縮欄+橫向捲動的處理 |
| repo 定位為「記錄庫」而非程式庫 | 產出物在 Figma 檔案裡，repo 保存 node ID 索引/規格/踩坑，供後續 session 接手 |

### 問題與解決方案（踩坑實錄）

#### 1. 平行 `use_figma` 斷線
- **症狀：** 同一則訊息平行發兩個 `use_figma`，回 `The socket connection was closed unexpectedly`
- **解法：** 對此檔案一次只發一個 `use_figma`；`whoami` 確認連線本身正常後改序列執行即恢復

#### 2. `get_metadata` 回應爆量
- **症狀：** 對 Jira-CARD 頁 node 呼叫 `get_metadata` 回 909,710 字元，超過 token 上限
- **解法：** 改用 `use_figma` 跑 JS 讀取腳本，只回傳需要的欄位（children 摘要、`findAllWithCriteria` 元件清單、關鍵字過濾的文字節點座標）

#### 3. 散落元素截圖不到
- **症狀：** 原稿表單元素是 page 層級 loose nodes 疊在 Group 上方，`get_screenshot(Group)` 只有背景 chrome
- **解法：** `use_figma` 內建臨時 slice 蓋住目標區域 → `await slice.screenshot()`（slice 天然含疊加內容）→ `slice.remove()`，一個呼叫內完成不留垃圾

```js
const s = figma.createSlice();
s.x = 2627; s.y = -1569; s.resize(1428, 1530);
await s.screenshot();
s.remove();
```

#### 4. `layoutMode` 翻轉後高度卡在 FIXED（本次最大坑）
- **症狀：** 把 HORIZONTAL auto-layout 改成 VERTICAL 後，`primaryAxisSizingMode` 停在 `FIXED`，舊高度變成新的固定高度，內容被裁切（Mobile 稿的下拉選單、儲值按鈕、插入標籤列全部被切半或消失）。更陰的是直接賦值 `primaryAxisSizingMode = "AUTO"` 有時**不生效**（讀回仍是 FIXED）
- **解法：** 用 `layoutSizingVertical = "HUG"` 設定（立即生效）；修復順序要**由內而外**（先子容器後父容器），一次掃全部：

```js
for (const row of form.children) {
  const subs = row.findAll(n => n.type === "FRAME" && n.layoutMode === "VERTICAL").reverse();
  for (const sub of subs) sub.layoutSizingVertical = "HUG";
  row.layoutSizingVertical = "HUG";
}
```

- **附帶教訓：** 用 `findAll(HORIZONTAL).find(有 INSTANCE)` 這種模糊選擇器選錯過目標（誤把 toggle 那列翻成直式，真正的選單列沒改到）；之後改用 `children[index]` 精準定位

### 產出索引

- 三張 RWD 稿 + 元件 + 規格卡的 node ID 全表見 [README.md](README.md)
- 最終截圖見 [assets/](assets/)

### 下一步（待議）

- [ ] 側欄導覽 icon 換成正式向量 icon（需 icon 來源）
- [ ] 如前端需要，可加 hover/error/disabled 狀態 variants
- [ ] 對話式訊息、訊息發送紀錄等其他頁籤的稿件

---

## 2026-07-07（下午）— StyleGuideLine 頁更新：Style Update 2026-07 框架

### 需求

Willie 提出：更新 Figma 檔案裡的 StyleGuideLine 頁——因為 Jira-CARD 是最新的設計內容，要把 Jira-CARD 的各類元件風格彙整到 StyleGuideLine，並以 StyleGuideLine 的內容作為 OP style skill 的依據。

### 討論歷程

1. **盤點 StyleGuideLine 現況**：頁面已存在（`373:546`，617 節點），有舊版框架：BTN style `2377:5871`、pattern style-1~3、Color System `2377:6926`（黑條分區+色卡格式）
2. **關鍵發現**：舊版 Color System 是**藍/粉色系**（#356F8F 深藍家族、#FF6883 粉紅家族、#D6BB94 土黃家族）；Jira-CARD 最新設計已轉向**鮭橘 #EB8B6D 主色**——正是需要這次更新的原因
3. **決定不動舊內容**：新框架「Style Update 2026-07」放在頁面右側空位（x 7300），沿用舊版黑條分區的視覺語言，舊框架保留供歷史對照
4. **建置九個區塊**：Color Tokens（18 色含用途）、Typography（Inter 七級字階）、Buttons（SMS/Button 四 variants + pill + CTA）、Form Controls（Select/DateInput/Checkbox/Toggle/textarea）、Tabs & Navigation、Table（表頭+斑馬紋兩列）、Banner/Alert（兩種警示紅並列示範）、Radius & Spacing（2/4/6/8/99 圓角卡）、RWD 三斷點
5. **元件連動**：所有按鈕/表單/頁籤/導覽範例都是 MCP TEST 頁 SMS/* 元件的 instance（跨頁引用），改元件母版 style guide 會同步更新
6. **skill 更新**：op-style skill 改為指向 StyleGuideLine 的 `17421:2060` 作為正式視覺依據，並註明舊框架的藍/粉色系不要沿用

### 決策脈絡

| 決策 | 理由 |
|---|---|
| 新增框架而非改寫舊框架 | 舊框架非本次產出、可能有他人引用；新舊並存可對照色系演進 |
| 沿用黑條分區格式 | 與頁面既有視覺語言一致，團隊看習慣了 |
| 範例用 instance 而非重畫 | 與 MCP TEST 元件庫連動，單一事實來源 |
| 兩種警示紅並列示範 | #9E4B47（正式棕紅，全頁 148 處）與 #E25C5C（亮紅）用途不同，在橫幅範例裡各給一句實例 |

### 產出

- StyleGuideLine 頁「Style Update 2026-07」框架：`17421:2060`（1750×2669）
- 截圖：[assets/styleguideline-2026-07.png](assets/styleguideline-2026-07.png)
- skill 同步更新（本 repo [skills/op-style/SKILL.md](skills/op-style/SKILL.md) 與 `~/.claude/skills/` 生效版）

### 追加（同日稍晚）：位置修正 + Modal 區補齊

- **問題**：Willie 檢查 StyleGuideLine 回報「沒有更新新元件進去」——框架其實建好了，但放在頁面最右側空位（x=7300），視窗看不到 → **搬到舊 BTN style 框架正下方（x=-4850, y=3300）**，縮放整頁即可見。教訓：在多人使用的舊頁面加新內容，要放在既有內容的視覺動線上（正下方/正右方緊鄰處），不要放遠處空地
- **補缺**：發現「各類元件」漏了彈窗。Jira-CARD 的 NCC 聲明彈窗兩處皆為黑底線稿規格（非完稿），故彈窗完稿範式取自舊 StyleGuideLine 警告窗（黑標題列+米色標題字#D6BB94+pill按鈕 radius99），按鈕色由舊藍系（#70A5BE/#356F8F）更新為現行 token（負向灰#8D8D8D／正向#EB8B6D），新增第十區塊 Modal / Dialog（`17427:2096`）
- skill 補上彈窗規格與框架位置說明

### 追加二：彈窗改依 d_log_wring_ok_new 完稿（Willie 指定）

- Willie 指出彈窗應照 Jira-CARD 的 **`d_log_wring_ok_new`（`17121:1379`，638×339）**——這才是最新完稿，上一版取自舊警告窗+自行換色的版本作廢
- **取樣規格**：標題 16px **Inter Black** `#6C6C6C`＋右上✕；分隔線 `#356F8F` 2px；內文 14px `#404040`、連結/時間 `#0080FF`；按鈕等寬並排 gap22 高39 radius6——關閉=白底描邊 `#70A5BE`、確認=實心 `#FF6883` 白字
- **重要修正**：上一版註記「舊版藍系已淘汰」對彈窗是**錯的**——最新彈窗完稿仍沿用藍/粉色系（同舊 Color System），鮭橘只是表單/CTA 主色。skill 與 guide 已更正
- Modal 區改為完稿複刻（深色遮罩示意容器 `17431:2094`），色票區補 dialog-confirm `#FF6883`、link-blue `#0080FF` 兩張色卡
- 教訓：元件範式要以「完稿節點」為準，不要從結構相似的舊元件推測换色；找完稿時先用名稱搜尋（`d_log*`）而非只掃座標區域

---

## 2026-07-07 — 建立 op-style skill（風格規範固定化）

### 需求

Willie 提出：想建立 Figma style guide 的 Claude Code skill，讓之後的設計工作都跑一樣的風格；**僅限 OP 電商系統專案**，如果指明是別的產品就不套用。

### 討論歷程

1. **選型**：skill 放個人層級 `~/.claude/skills/op-style/SKILL.md`（Willie 的 session 都在家目錄跑，無固定專案資料夾）；「僅限 OP」靠 frontmatter description 的觸發/排除條件控制——描述寫明觸發情境（file key `YOUR_FIGMA_FILE_KEY`、提到 OP/MCP TEST/Jira-CARD、後台 UI），並明確寫 "Do NOT use for other products"
2. **補強資料**：對 Jira-CARD 做全頁掃描（8,586 節點），聚合 fills/strokes/字級/圓角頻率，比 07-03 只掃簡訊區域完整
3. **雜訊過濾**：Jira-CARD 混有大量規格標註，需排除標註色——紅箭頭 `#FF0000`（336 處 stroke）、桃紅 `#FF00D6`、綠 `#BFFF7F`、紫 `#630D8B`
4. **skill 內容**：色票 token 表（18 色）、字級階層、控制項規格、既有元件重用表（SMS/* 含 node ID 與 text prop）、RWD 三斷點慣例、操作守則（七條，含此檔案已知坑）

### 決策脈絡

| 決策 | 理由 |
|---|---|
| 個人 skill 而非 project skill | session 都在家目錄跑；範圍控制交給 description 觸發條件即可 |
| 全頁掃描而非沿用 07-03 區域取樣 | 區域取樣只覆蓋簡訊頁；全頁頻率統計能看出真正的主力 token（14px 字 1,055 處、radius 6 有 466 處） |
| 警示紅改列兩色 | 全頁文字 `#9E4B47`（棕紅，148 處）比 07-03 目測的 `#E25C5C` 更接近正式警示色，兩者並列標明用途 |
| 紫色系標記「未驗證」 | `#745BFF` 系出現 141 處但無法確認是 UI 還是標註，寫進 skill 提醒先問用戶 |
| skill 同步一份進 repo | 個人 skill 不在版控內；repo 留副本讓規範可追溯、可在其他機器還原 |

### 新發現（相對 07-03 的修正）

- 字級主力是 **14px**（07-03 稿多用 14，與全頁統計一致）；頁面大標 26px
- 圓角頻率：6 > 2 > 4 > 8；藥丸形 99
- Header 米色有兩個近似值 `#DDBE94`/`#D6BB94` 並存；側欄藍也有 `#70A5BE`/`#7CA3BB`/`#356F8F` 家族

### 產出

- `~/.claude/skills/op-style/SKILL.md`（生效中，下次 session 自動可用）
- repo 副本：[skills/op-style/SKILL.md](skills/op-style/SKILL.md)

---

## 2026-07-03 — 簡訊發送頁面 RWD 設計稿（初版完成）+ 建立本 repo

### 需求

Willie 提出：「根據 Jira-CARD 裡面的元件，幫我作一個簡訊發送頁面的 Figma 設計稿，也放在 MCP TEST 裡面。這是要給前端工程師的，請幫我也做好網頁 RWD 架構。」

延續先前 session（曾在 MCP TEST 頁畫過元件，該 session 未留記錄，本次已補存 Claude memory + 本 repo）。

### 討論歷程

1. **拿到兩個入口連結**：Jira-CARD `13731-734`、MCP TEST `17295-1455`（同一檔案 `YOUR_FIGMA_FILE_KEY`）
2. **探索 Jira-CARD**：發現它是整頁 2528 個子節點的工作稿（截圖+散落矩形/文字，無 auto-layout）。以關鍵字（簡訊/傳送對象/發送）掃描文字節點，定位出「發送簡訊」功能的新版 web 設計（x≈2600-4100）與手機版 iPhone 14 Pro frames（`13740:6515` 等）
3. **取得原稿視覺**：手機版 frame 截圖完整；web 版因表單元素是 page 層級 loose nodes，截 Group 只有 sidebar+header → 用臨時 slice 截區域解決（見踩坑 #3），拿到完整 web 版規格：頁籤列、剩餘點數橫幅、傳送對象/訂單日期/運送方式/訂單選擇、訂單列表表格、訊息內容+插入標籤、確認扣點送出 CTA
4. **色票與字型**：不目測截圖，直接從原稿節點取樣 fills/strokes/fontName —— 主色 `#EB8B6D`、標籤藍 `#4D76E2`、側欄 `#7CA3BB`、橫幅底 `#FBF8E5`、邊框 `#AEB5BC`、文字 `#757577`/`#35393F`；字型 Inter 16px（原稿即 Inter）
5. **元件先行**：先在 MCP TEST 建 7 組本地元件（Button×4 variants、Select、DateInput、Checkbox、Toggle、Tab×2、NavItem×2），全部掛 text component property，之後三張稿都用 instance 組裝
6. **Desktop 1440 逐段組裝**：wrapper→sidebar→header→內容（標題/頁籤/橫幅/表單/表格/CTA），每段一個 `use_figma` 呼叫，段段截圖驗證
7. **Tablet 768 = clone Desktop 改造**：刪側欄、header 下加橫向導覽列、padding 32→24，auto-layout 自動 reflow，一次到位
8. **Mobile 375 = clone Tablet 改造**：精簡 header、label 改欄位上方、控制項全寬、表格砍電話欄、CTA 全寬。這步踩到 layoutMode 翻轉的 FIXED 高度 bug（見踩坑 #4），前後修了四輪截圖驗證才全部收斂
9. **收尾**：三張稿上方加斷點標註 + RWD 規格卡（`17394:1795`），關鍵資訊存入 Claude memory
10. **建立本 repo**：確認 GitHub 上 26 個 repo 均無此專案 → 新建 private repo 保存記錄

### 決策脈絡

| 決策 | 理由 |
|---|---|
| 重繪而非搬移原稿 | 原稿是散落矩形無 auto-layout，搬過去對前端沒用；重繪成 auto-layout 稿改寬度會自動 reflow，可直接驗證斷點行為 |
| 色票從節點取樣而非看截圖 | 截圖有壓縮色差；`fills` 取樣拿到的是精確值 |
| 元件化先行（7 組 SMS/* components） | 三張稿共用同一批 instance，之後改元件一處全稿同步；這也是 Figma 設計系統的正確做法 |
| Tablet/Mobile 用 clone 改造而非重建 | 省一半以上呼叫數，且保證三稿內容一致（同 instance 覆寫） |
| 表格 Mobile 砍「電話號碼」欄 | 對照原稿手機版即是縮欄+橫向捲動的處理 |
| repo 定位為「記錄庫」而非程式庫 | 產出物在 Figma 檔案裡，repo 保存 node ID 索引/規格/踩坑，供後續 session 接手 |

### 問題與解決方案（踩坑實錄）

#### 1. 平行 `use_figma` 斷線
- **症狀：** 同一則訊息平行發兩個 `use_figma`，回 `The socket connection was closed unexpectedly`
- **解法：** 對此檔案一次只發一個 `use_figma`；`whoami` 確認連線本身正常後改序列執行即恢復

#### 2. `get_metadata` 回應爆量
- **症狀：** 對 Jira-CARD 頁 node 呼叫 `get_metadata` 回 909,710 字元，超過 token 上限
- **解法：** 改用 `use_figma` 跑 JS 讀取腳本，只回傳需要的欄位（children 摘要、`findAllWithCriteria` 元件清單、關鍵字過濾的文字節點座標）

#### 3. 散落元素截圖不到
- **症狀：** 原稿表單元素是 page 層級 loose nodes 疊在 Group 上方，`get_screenshot(Group)` 只有背景 chrome
- **解法：** `use_figma` 內建臨時 slice 蓋住目標區域 → `await slice.screenshot()`（slice 天然含疊加內容）→ `slice.remove()`，一個呼叫內完成不留垃圾

```js
const s = figma.createSlice();
s.x = 2627; s.y = -1569; s.resize(1428, 1530);
await s.screenshot();
s.remove();
```

#### 4. `layoutMode` 翻轉後高度卡在 FIXED（本次最大坑）
- **症狀：** 把 HORIZONTAL auto-layout 改成 VERTICAL 後，`primaryAxisSizingMode` 停在 `FIXED`，舊高度變成新的固定高度，內容被裁切（Mobile 稿的下拉選單、儲值按鈕、插入標籤列全部被切半或消失）。更陰的是直接賦值 `primaryAxisSizingMode = "AUTO"` 有時**不生效**（讀回仍是 FIXED）
- **解法：** 用 `layoutSizingVertical = "HUG"` 設定（立即生效）；修復順序要**由內而外**（先子容器後父容器），一次掃全部：

```js
for (const row of form.children) {
  const subs = row.findAll(n => n.type === "FRAME" && n.layoutMode === "VERTICAL").reverse();
  for (const sub of subs) sub.layoutSizingVertical = "HUG";
  row.layoutSizingVertical = "HUG";
}
```

- **附帶教訓：** 用 `findAll(HORIZONTAL).find(有 INSTANCE)` 這種模糊選擇器選錯過目標（誤把 toggle 那列翻成直式，真正的選單列沒改到）；之後改用 `children[index]` 精準定位

### 產出索引

- 三張 RWD 稿 + 元件 + 規格卡的 node ID 全表見 [README.md](README.md)
- 最終截圖見 [assets/](assets/)

### 下一步（待議）

- [ ] 側欄導覽 icon 換成正式向量 icon（需 icon 來源）
- [ ] 如前端需要，可加 hover/error/disabled 狀態 variants
- [ ] 對話式訊息、訊息發送紀錄等其他頁籤的稿件

## 2026-11-16 開團管理 /group/list：新增「搜尋團別名稱」＋「排序：時間最新」

- **需求（Willie）：** next-gen `/admin/group/list` 篩選列（全部社團那一行）新增「搜尋團別名稱」（中文輸入）與「排序：時間最新」，畫面放 MCP TEST
- **做法：** 從 OP_all `/group/list`（`17445:89`）clone 兩份到 MCP TEST 新 Section `17918:5244`（x=24000）：現況 `17918:5245`、改版 `17918:6254`，皆 `clipsContent=true`（守則 #8）
- **擷取稿體檢（守則 #13）：** 兩份的 3 個空 Dropdown 補回選中值「全部社團／全部狀態／50筆」＋ polygon caret
- **新增控件（改版稿篩選列 `17918:6268`，NONE layout 依原稿排法）：** 排序下拉 `17918:7485`（clone 50筆下拉、寬 150、預設「排序：時間最新」）緊接 50筆右側；搜尋輸入框 `17918:7488`（寬 240、放大鏡 icon clone 自搜尋鈕、placeholder 灰 #ADB5BD）。樣式沿用該頁原生控件（邊框 #CED4DA、radius 4、高 34、Open Sans 13px）而非 SMS 元件，以和同列既有下拉一致
- **註記：** 紅色虛線框 `17918:7494`；需求說明卡 `17918:7495`（排序選項建議 時間最新/最舊、團別名稱模糊比對、搜尋鈕/Enter 觸發、AND 合併、重置鈕清空、未設定開團時間排最後——後兩項為建議，待確認）
