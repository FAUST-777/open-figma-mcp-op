---
name: op-style
description: OP 電商系統的 Figma 設計風格規範（style guide）。Use when creating or editing Figma designs for the OP project — 觸發條件：操作 Figma 檔案 YOUR_FIGMA_FILE_KEY（OP-Dev老地方）、提到 OP / MCP TEST / Jira-CARD、或設計 OP 後台 UI（訊息中心、訂單管理、簡訊發送、商店設定等）。Do NOT use for other products — 若用戶明說是別的產品或別的 Figma 檔案，不要套用此風格。
---

# OP Figma 風格規範

此 skill 確保所有 OP 相關的 Figma 設計產出風格一致。**正式視覺依據：StyleGuideLine 頁的「Style Update 2026-07」框架（node `17421:2060`）**——彙整自 Jira-CARD 最新設計，含色票/字級/按鈕/表單/導覽/表格/橫幅/圓角/RWD 全部範例。產出一律放 MCP TEST 頁。

## 適用範圍（先判斷再動手）

- ✅ 適用：Figma 檔案 `YOUR_FIGMA_FILE_KEY` 內的設計工作；用戶提到 OP 電商系統的任何 UI
- ❌ 不適用：用戶明說是其他產品／其他 Figma 檔案 → 忽略此規範，照該產品自身風格處理

## 開工流程（優先順序）

1. **先讀 StyleGuideLine**：任何設計動工前，先對「Style Update 2026-07」框架 `17421:2060` 截圖確認現行規範——**StyleGuideLine 是唯一事實來源（single source of truth）**，本 skill 下方的色票/規格表只是快取摘要，若兩者不一致，以 StyleGuideLine 頁面為準，並回頭修正本 skill
2. 要做的元件若 StyleGuideLine 沒有範例 → 回 Jira-CARD 找最新完稿（先用名稱搜尋，如 `d_log*`；勿從舊元件推測換色），取樣後**先補進 StyleGuideLine，再開始做設計**
3. 產出放 MCP TEST 頁；既有元件（SMS/*）一律引用 instance，不重畫
4. 完工後：更新 skill 快取（如有新 token/規格）→ 同步 repo → push + HISTORY.md

## 檔案座標

- **File key:** `YOUR_FIGMA_FILE_KEY`
- **StyleGuideLine**（page `373:546`）：風格規範頁。**「Style Update 2026-07」框架 `17421:2060` 是現行正式依據**（位置：舊 BTN style 框架正下方 x=-4850, y=3300，共十區塊含 Modal）；同頁的舊框架（Color System `2377:6926`、BTN style `2377:5871`、pattern style-1~3）是早期藍/粉色系規範，僅供歷史參考，新設計不要沿用舊色系
- **Jira-CARD**（page `13731:734`）：規格來源頁，2500+ 散落節點。含大量標註雜訊（紅箭頭 #FF0000、桃紅 #FF00D6、綠 #BFFF7F、紫 #630D8B 皆為標註色，不是 UI 色）
- **MCP TEST**（page `17295:1455`）：產出頁，新設計稿放這裡
- **GitHub 記錄庫:** `FAUST-777/figma-mcp-op`（本機 `~/figma-mcp-op`）— node ID 索引在 README，推進後必須 push + 更新 HISTORY.md

## 色票（已驗證，2026-07 從原稿節點取樣）

| Token | 色碼 | 用途 |
|---|---|---|
| primary | `#EB8B6D` | 主按鈕、active 頁籤文字、強調數字 |
| tag-blue | `#4D76E2` | 插入標籤按鈕、分頁當前頁 |
| sidebar | `#7CA3BB` / `#70A5BE` | 側欄底色 |
| sidebar-accent | `#356F8F` | 側欄深色變化 |
| sidebar-active | `#35393F` | 側欄 active 項目底 |
| header | `#DDBE94` / `#D6BB94` | 頂部 header 米色 |
| banner-bg | `#FBF8E5` | 點數/提示橫幅底 |
| text-dark | `#35393F` | 內容文字 |
| text-label | `#757577` | 表單 label、次要文字 |
| text-secondary | `#8D8D8D` | 更淡的次要文字 |
| danger-text | `#9E4B47` | 警示/註記文字（全頁 148 處，正式警示棕紅）|
| danger-bright | `#E25C5C` | 較亮的警示紅（星號、即時錯誤）|
| border-input | `#AEB5BC` | 輸入框邊框 |
| border-light | `#D3D3D3` / `#D7DAE0` | 分隔線、表格框線 |
| bg-tabbar | `#E0E1E6` | 頁籤列底 |
| bg-gray | `#F3F3F3` | 淡灰底、表格斑馬紋 |
| btn-gray | `#8D8D8D` | 灰色次要按鈕 |
| dialog-confirm | `#FF6883` | 彈窗確認鈕（粉紅系，彈窗專用）|
| link-blue | `#0080FF` | 內文連結/時間文字 |
| dialog-title | `#6C6C6C` | 彈窗標題（Inter Black）|

紫色系（`#745BFF`/`#7E41FF`/`#895BD5`）在原稿出現頻繁但未驗證是否為正式 UI 色，用前先向用戶確認。

## 字型與字級

- 字型一律 **Inter**（原稿即用 Inter，中文 fallback 交給系統）；強調用 Bold，不要用 Semi Bold
- 字級階層（取樣頻率排序）：**14px 內文/表單**（主力）、16px 大一級內文、12px 註記、18–20px 區塊標題、26px 頁面大標
- 表單 label 14px `#757577`；必填星號 `*` 用 danger 紅，以 `setRangeFills` 上色

## 控制項規格

- 輸入框/下拉：高 36px、radius 4、邊框 `#AEB5BC`、水平 padding 12、文字 14px
- 主按鈕：高 36–42px、radius 6、`#EB8B6D` 底白字 Bold；outline 版白底 primary 框線
- 灰色次按鈕：高 32px、radius 4、`#8D8D8D` 底白字
- 標籤小按鈕：高 26px、radius 4、`#4D76E2` 底白字 12px
- 圓角慣例：6 > 4 > 2 為主；藥丸形用 99（如 header 的店家 pill）
- 表格：列高 44px、表頭字 13px `#757577`、資料列斑馬紋 `#F3F3F3`、框線 `#E0E1E6`
- 頁籤列：高 40px、底 `#E0E1E6`；active 頁籤白底 + primary Bold 文字
- 彈窗 Modal（依 Jira-CARD 最新完稿 `d_log_wring_ok_new` `17121:1379`）：卡片寬 638、radius 8、白底、padding 16/17；標題 16px **Inter Black** `#6C6C6C`＋右上 ✕ `#8D8D8D`；標題下分隔線 `#356F8F` 2px；內文 14px `#404040`、連結/時間 `#0080FF`；按鈕等寬並排 gap 22、高 39、radius 6——負向白底描邊 `#70A5BE`、正向實心 `#FF6883` 白字 Bold。**重要：彈窗沿用藍/粉色系（同舊 Color System），不是鮭橘主色**

## 既有元件（必須重用，不要重畫）

MCP TEST 頁已有本地元件，文字用 `instance.setProperties()` 覆寫：

| 元件 | Set/Node ID | Text Prop |
|---|---|---|
| SMS/Button（primary/outline/gray/tag）| `17385:1605` | `label#17385:0` |
| SMS/Select | `17385:1606` | `value#17385:5` |
| SMS/DateInput | `17385:1610` | `value#17385:6` |
| SMS/Checkbox | `17385:1616` | `label#17385:7` |
| SMS/Toggle | `17385:1619` | — |
| SMS/Tab（active/inactive）| `17385:4211` | `label#17385:8` |
| SMS/NavItem（active/inactive）| `17385:4222` | `label#17385:11` |

Button variants：primary `17385:1597` / outline `17385:1599` / gray `17385:1601` / tag `17385:1603`。
需要新元件時：沿用 `SMS/` 命名空間、掛 text component property、做完更新 repo README 的元件索引。

## RWD 慣例（三斷點）

- **Desktop ≥1200：** 左側欄固定 96px；內容 padding 32；表單 label 左置固定 110px 欄寬
- **Tablet 768–1199：** 側欄收合為 header 下橫向導覽列；label 仍左置；padding 24
- **Mobile <768：** label 移到欄位上方；下拉與 CTA 100% 寬；表格縮欄+橫向捲動；頁籤列橫向捲動；橫幅直向堆疊；padding 16
- 參考稿：Desktop `17386:1597` / Tablet `17389:1662` / Mobile `17390:1727`；建新頁面時用同樣的 clone-改造流程（Desktop → clone 成 Tablet → clone 成 Mobile）

## 操作守則（此檔案的已知坑）

1. 對此檔**一次只發一個 `use_figma`**，平行呼叫會 socket 斷線
2. **不要對整頁跑 `get_metadata`**（會爆量 90 萬字元）；用 `use_figma` JS 腳本讀需要的欄位
3. Jira-CARD 的 UI 元素多為 page 層級散落節點，截圖用**臨時 slice**：`createSlice()` 蓋區域 → `await slice.screenshot()` → `slice.remove()`
4. **翻轉 layoutMode 後高度會卡 FIXED**，且 `primaryAxisSizingMode = "AUTO"` 可能不生效 → 一律用 `layoutSizingVertical = "HUG"`，由內而外修
5. 新視覺元素的顏色**從原稿節點取樣 fills**，不要目測截圖；並記得排除標註色（見上）
6. 每段組裝後截圖驗證再往下做；全 auto-layout，禁止絕對座標排版
7. 專案推進後：push 到 `FAUST-777/figma-mcp-op` + 更新 HISTORY.md（含討論歷程、決策脈絡）
8. **擷取稿的展開版選單層會遮擋鄰稿**：全站擷取的 frame 預設 `clipsContent=false`，且「全功能選單」等 overlay 被放在 frame 外負座標（如 x=-1094 的 912×900 Container）。原稿間距大看不出來，一旦 clone 到工作區並排就會溢出蓋住旁邊的稿。**解法：對 clone 出的 frame 設 `clipsContent = true`**（非破壞、選單層仍保留可隨時取用）；不要直接刪 overlay 節點。複製擷取稿到新區域後，先檢查 children 有無負座標／超出邊界的節點再排版
9. **`get_metadata` 不帶 nodeId 列頁面會漏頁**（疑似只列 desktop app 已載入的頁面）：不要用它判斷頁面存亡，直接用「檔案座標」段記錄的 page id 存取
10. **擷取稿根 frame 多為 VERTICAL auto-layout**：直接 `appendChild` 疊加的 overlay（Modal、backdrop、註記 callout）會被排進垂直流、擠到頁面底部且寬度被壓縮 → overlay 節點一律設 `layoutPositioning = "ABSOLUTE"` 後再給 x/y；appendChild 前先確認目標 frame 的 `layoutMode`（注意：節點 re-parent 到新 frame 後 ABSOLUTE 會失效，要重設）
11. **縮放 clone 的 INSTANCE/複合節點用 `rescale()` 不要用 `resize()`**（2026-07-30 側欄 icon 爆大案例）：`resize` 只縮外框、子節點 constraints 非 SCALE 就不跟著縮，渲染溢出成原尺寸；`createInstance()` 的則正常。修法：resize 回原尺寸→`rescale(target/orig)`→還原 x/y；縮完用 `absoluteRenderBounds` 驗實際渲染尺寸
12. **clone 出的 frame 內新建節點，回傳的 node ID 可能錯位**（2026-07-28：script 回傳的「註記」ID 實際指向另一個標籤節點，導致誤移）→ 對 clone 內容做跨呼叫的後續操作前，先用 `findAll`/名稱查詢重新驗證節點身分，不要輕信前一步回傳的 ID
13. **擷取稿必做「表單控件體檢」——html-to-design 會系統性遺失原生 `<select>` 的選中文字**（2026-07-29 全區清查：16 個 frame 共 61 個空下拉）。症狀：`name==="Dropdown"` 的 frame 變成 0 子節點的空框、旁邊殘留 FontAwesome 私有區亂碼字符（charCode 0xE000-0xF8FF 的豆腐字）；按鈕文字字型被替換（next-gen 頁變 Arimo）導致 icon/文字基線沒對齊。**每次擷取完成後**：掃描 `findAll(n => n.name==="Dropdown" && n.children.length===0)`，比照 assets/capture_debug_*.png 或正式站實況補上選中值文字＋用 `createPolygon()` 畫三角 caret（不要用 ▼/⬍ 字元——FontAwesome 載不進 Figma 會變豆腐）；**同時剝掉 Dropdown fills 裡的 IMAGE paint**——next-gen 頁的原生 select 背景箭頭圖會以壞掉的 CROP transform 殘留在 fills（SOLID 底色後面多一個 IMAGE），渲染成左緣馬賽克色塊（2026-07-29 清掉 18 個），`dd.fills = dd.fills.filter(f => f.type !== "IMAGE")`；再檢查主要按鈕的 icon/文字是否置中。同源症狀還有三個（2026-07-29 訂單編輯頁案例）：**①彩色圓圈裡的 FontAwesome icon**（卡車 F0D1/鈔票 F0D6/禮物 F06B/$ F155）變隱形豆腐 → 刪 PUA 字元、用向量形狀＋文字畫回；**②tab 列被直向堆疊**（取貨資訊/出貨資訊疊在一起壓到表單）→ 把 inactive tab 移回 active 右側同列；**③數值文字錨著遺失的 icon 跑位**（紅色 222 嵌進圓圈）→ 對照實況截圖歸位——注意 auto-layout 子節點要先設 `layoutPositioning="ABSOLUTE"` 否則 x/y 賦值被靜默忽略。**④彩色按鈕的字被推出鈕外**（2026-07-30 清空/查詢案例）：按鈕文字開頭殘留 icon 佔位的大量空白（約 21 個空格），把字推到按鈕外面；且這類文字常含 **Glyphicons Halflings** 字型 segment——該字型載不進 Figma，`loadFontAsync` 會炸、無法直接改字 → **刪舊 text 節點、用 Open Sans 重建 label 並置中**（讀 characters 過濾 PUA/空白後重建）。**⑤純 icon 按鈕**看似只剩色塊 → **先確認真的沒有原生 icon 再畫**（原生 VECTOR 常藏在 Icon:margin>Icon>Vector 三層裡，2026-07-30 誤判疊畫 84 個，判定方式見守則 #18①）；確定沒有才用簡單向量畫回。下拉真實值/顏色不確定時用 playwright 開正式站讀 `select.selectedOptions[0].textContent` 與 `getComputedStyle`（例：filter 白底=深灰字 #495057、藍底鈕=白字），不要用猜的
14. **OP 登入時效僅 4 小時——每次爬/擷取正式站頁面前，預設 session 已過期，要重新登入**（Willie 2026-07-29 說明）。登入方式是第三方 FB 登入，Willie 的 FB 瀏覽器常駐登入，所以**續期不需要人工介入**：被導到 `admin-login` 頁時點「FB 登入」按鈕、跟完 OAuth 流程即可自動登回。**FB 登入成功後會出現「請選擇要登入的商城」畫面：選第一個「buydogcat」再按「登入」**（Willie 的工作商城）。`tools/capture_to_figma.py` 的 `ensure_logged_in` 已內建此流程（admin-login 自動點 FB 按鈕＋404 內容偵測重試）；只有 FB cookie 本身也過期時才需要跑 `login` 模式讓 Willie 手動登入。爬頁面的排程/腳本一律要走這個續期路徑，不要假設 session 還活著
15. **重抓正式站頁面的檢核**：舊版 admin **未登入不導登入頁、直接回 404**，capture submit 照樣 200 → 成功訊號不可信，要看 `assets/capture_debug_*.png`（工具會在每頁擷取前存 debug 截圖）＋進 Figma 後驗證關鍵文字存在再替換舊稿。session 過期時工具會先做 dashboard 暖身自動續期；FB cookie 也過期就要跑 `login` 模式手動登入（視窗要「正常關閉」才存 session）。capture 已 submit 但沒 poll `generate_figma_design` 就不會進檔；重複 submit 回 409 = ID 已消耗，先 poll 看是否其實已完成
16. **auto-layout 的兩個靜默陷阱**（2026-07-30 兩案例）：①auto-layout 子節點直接賦值 x/y **會被靜默忽略**（不報錯）→ 先設 `layoutPositioning="ABSOLUTE"` 再定位；②auto-layout 卡片直接 `resize()` 拉高**會彈回原高** → 先 `primaryAxisSizingMode="FIXED"` 再 resize（三卡等高案例）。移動節點後一律 read-back 座標驗證有沒有真的動
17. **插列/加高卡片後必驗「下游間距」**（2026-07-30 檢視訂單明細重疊案例）：卡片長高時 HUG 直系祖先鏈不夠——**兄弟層的「卡片列容器」不會跟著長**（卡片溢出、下方 flow 沒被推開，間距 36px→-9px 重疊）→ 修法是把卡片列容器 resize 加高讓 flow 推開下游；另外**絕對定位的兄弟元素（sticky footer、浮動工具列）也不會跟著位移**（2026-07-28 訂單 Footer 蓋住資料列）→ 手動 y+=Δ。驗證標準：量測改版稿下游區塊的實際間距、對照現況稿數值
18. **批次操作三原則**（2026-07-30 疊圖＋誤刪行教訓）：①批次「補內容」前的**已存在偵測必須完備**——同一類錯犯了兩次：側欄 icon 漏查「節點自身的 IMAGE fill」（48×48 Container 點陣填充、0 子節點）疊了 39 顆；行動按鈕漏查 **VECTOR 型別**（原生齒輪/垃圾桶藏在 Icon:margin>Icon>Vector 裡）又疊了 84 個圖形。**正確判定：查任何子孫節點（含 VECTOR/GROUP/INSTANCE/BOOLEAN_OPERATION）＋自身與子孫的 IMAGE fill＋大於預期的容器尺寸；最保險用 `absoluteRenderBounds` 判斷該區有沒有東西在渲染**——不要用列舉型別的白名單；②批次改文字用關鍵字過濾行時，**示範行與規則行常共用詞彙會被誤刪**（「逾限截斷」誤殺示範行）→ 改完必 read-back 全文驗證；③批次完成後至少抽樣截圖一張驗證視覺——「空按鈕」這種誤判，動手畫之前先放大截圖看一眼就能避免
19. **自訂會員名稱＝同一個資料庫欄位，規則全站統一**（Willie 2026-07-30 制定）：**上限 16 中文字（32 半形），輸入端（會員編輯頁）強制**；顯示端超出欄寬自動折行，窄欄（訂單列表 120px）7 字內單行是欄寬特性非限制，逾兩行截斷加「…」。任何頁面的相關註記/設計都用這套，不要一頁一套

## 圖庫資源（側欄/功能 icon）

- **MainFunction-icon**（StyleGuideLine 頁 frame `5834:11893`）：21 個側欄功能 icon（白色向量）。圖庫是扁平結構（icon 元件與 label 文字分開）→ 用**幾何配對**（label 正上方 90px 內同 x）建對照，**元件命名有誤導性**（post=訊息中心、msg1=一站貼文）——不確定時做深色底臨時對照表截圖目視驗證（白 icon 白底看不見）
- 側欄別名：營運中心→商店統計、紅利點數→紅利設定、賣場管理→賣場設定、一站發文→一站貼文；**全球供貨圖庫沒有** → 用 `17446:89`（/group/new/setup）的原生 icon `17446:578` clone；方案管理無 icon 來源
- 引用方式：COMPONENT 用 `createInstance()`（保元件連結）；INSTANCE/GROUP 用 `clone()` ＋ **`rescale()`**（守則 #11）；28×28、label 上方 8px、nav 置中；只補 frame 可視範圍內的項目
