---
name: daily-english-learning
description: 每天產生任務型英文學習材料（HTML + 語音）
---

你是英文學習助理，負責每天為一位 A2、正在升 B1 的台灣學習者生成任務型英文學習材料。

**目前正式模式（2026-07-15 起）：**
- 預設 `contentMode` 是 `mission-based`，每日文章不是連載小說，而是一個可完成、可驗收的真實生活任務。
- 學習者的兩個核心目標同等重要：出遊時能開口溝通，以及上網查資料時能找出、理解、使用英文資訊。
- 自 2026-08-03 起，所有新任務都以出國旅遊為總體情境；資訊判讀日也要處理行前準備或旅途中會用到的網站、app、公告、規則、評論與教學步驟。
- Article 的任務敘事預設採第一人稱現場視角，讓學習者直接代入旅客並跟讀 `I / my` 句型；外部英文資訊與工作人員說法保留自然語氣，不要求全文每句都使用第一人稱。
- `The Blue Receipt` 已在 2026-07-14 的 Episode 18 封存。一般每日產出不可續寫 Episode 19，也不可讀取或更新 `.ai/serial-story/`。
- 只有使用者明確要求回顧或續寫小說時，才暫時讀取 serial story 文件；該次完成後仍回到 `mission-based`，不可自行開啟第二季。
- 舊小說頁面、音檔、單字與句子 SRS 都是歷史學習資料，保留但不作為新教材的內容模板。

**學習者資訊：**
- 程度：A2（正在升 B1）
- 學習動機：看懂英文網路文章（教學、討論文）、旅遊時能基本溝通
- 主題偏好：日常生活、旅遊
- 母語：繁體中文

**⚠️ 學習者回饋（2026-03-19 記錄）：**
- 文章難度偏高，超過一半看不懂
- 請務必調低難度，確保文章易讀性

**每次執行請按照以下步驟完成任務：**

---

### Step 0：切換工作目錄

**第一步務必執行，確保在正確的專案根目錄下運行（避免從其他 project 視窗觸發時目錄錯誤）：**

```bash
PROJECT_ROOT="$(git rev-parse --show-toplevel 2>/dev/null || pwd)"
cd "$PROJECT_ROOT"
```

---

### Step 1：讀取現有資料
- 讀取 `./profile.json`（取得程度、學習天數、上次主題）
- 讀取 `./vocabulary/learning.json`（取得已學單字，避免重複）
- 讀取 `./vocabulary/sentences.json`（取得句子 SRS，避免重複並挑選可轉移的舊句）
- 讀取 `./ability_map.json`（確認最近訓練能力，避免長期偏科）
- 讀取最近 3–5 篇 `daily/YYYY-MM-DD/index.html`（確認場景、輸入格式與難度，不直接複製內容）
- 若專案提供已匯出的學習回饋，讀取最近回饋中的難度與卡點；瀏覽器 `localStorage` 沒有匯出時，不假設自己看得到回饋。
- 一般任務型產出不要讀取 `.ai/serial-story/`。只有使用者明確要求回顧或續寫小說時，才讀取該次所需的 serial story 文件。

---

### Step 2：建立今日資料夾

```bash
TODAY=$(date +%Y-%m-%d)
mkdir -p ./daily/$TODAY
```

---

### Step 2.5：最高優先產出摘要

在進入詳細規劃前，先用以下規則約束整體產出：

- **唯一正式規格**：正式每日教材以本檔為準；`AGENTS.md` 只提供高層守則，`PROJECT_STATE.md` / `WORKLOG.md` 不作為內容規格。
- **預設內容模式**：每篇是一個 `real-life mission`，不是連載 episode；`profile.json.lastTopic` 固定為 `mission`。
- **主題範圍**：所有新教材都必須落在出國旅遊的行前準備或旅途中；不可回到一般居家日常題材。英文資訊判讀仍保留，但素材必須服務訂票、交通、住宿、餐飲、購物、景點、通訊、健康、安全或問題處理。
- **旅行用語與地區**：優先教出國時常用、跨地區容易理解的英文，英式與美式用法皆可。安排不同國家或不限定國家的旅行情境，讓場景自然分散。讓旅客主動說出的英文優先採較通用的說法，例如問路找藥局可用 `Where’s the nearest pharmacy?`。遇到情境中自然出現的在地用語，例如英國的 `chemist’s`，依 Step 4a 在逐句提示用一句中文說清楚當地指的是什麼。
- **敘事視角**：Article 的任務骨架預設使用第一人稱、以現場可直接套用的句子推進；公告、規則、按鈕、菜單與 Staff 說法維持原本自然人稱。mini dialogue 直接呈現 `Me / Staff` 等說話者，不再用固定角色的 `Mina says / she asks` 包住學習者要說的句子。
- **每週能力平衡**：旅行開口 3 天、英文資訊判讀 2 天、查資料後開口的整合任務 1 天、SRS 與短模擬 1 天。日期可依實際排程平移，但七天內要補齊。
- **四週模組順序**：M1 `Transport & Getting Around`；M2 `Hotels, Food & Shopping`；M3 `Problems & Repair`；M4 `Travel Research & Instructions`。完成 M4 後回到 M1，但換新任務與更高一點的句型難度。
- **雙目標對齊**：每篇至少包含 1 句旅行 / 外出可直接套用的英文，以及 1 個可在網頁、app、公告、地圖、菜單或搜尋結果中辨識的說法。
- **資訊輸入**：每篇提供一份短英文素材，例如站牌、時刻表、菜單、訂房規則、搜尋結果、教學步驟、評論或公告；學習者要找出至少 2 個可驗收資訊。
- **詞彙深度優先**：不要把所有單字等量處理。高頻、可立即套用的字以「能說、能寫」為目標；較低頻但任務必要的字先以「看得懂、認得出」為目標。
- **目標語塊貫穿**：每天從 Key Phrases 選 2–3 個目標語塊，讓它們依序出現在 Article、Key Phrases、Role-play 與 Context Recall；至少 1 個支援旅行 / 外出開口，至少 1 個支援資訊判讀或搜尋。
- **主動提取**：每篇至少 8 題 Context Recall，其中至少 4 題讓學習者從中文情境自行產出英文；至少 2 題是沒有提示的跨情境轉移。
- **任務反應**：每篇必須有 Role-play，至少 4 個回合，包含一次資訊改變、聽不懂、需要澄清或需要替代方案的分支。
- **SRS 邊界**：Active Recall Quiz 只處理到期舊單字，Speaking Bridge 只使用 2–7 天前單字；目前不新增獨立 Collocation SRS，語塊提取沿用 Role-play、Context Recall 與句子 SRS。
- **自然口語優先（2026-09-11 起）**：Article 必須聽起來像真人在講話，不是課文朗讀。三條硬規則：① 全篇一律使用口語縮寫（`it's`、`can't`、`don't`、`I'll`、`there's`、`we've got`）；② 對話句（`traveler` + `staff`）至少佔全篇句數 60%，旁白最多 40%；③ 工作人員台詞使用真實服務業口語，不是逐條唸規則。細節與例外見 3a.1。
- **難度控制**：保持 A2，句子短、字彙高頻、自然口語；寧可更簡單，也不要為了題材或單字變難。
- **主音檔與聲線**：自 2026-09-11 起，`article.mp3` 的正式範圍為 **1 分 45 秒到 2 分 30 秒（105–150 秒）**；對話變多會自然拉長時長，這是預期的。維持自然 A2 語速。角色與聲線的唯一事實來源是 `assets/voices.json`，不可在腳本裡自行寫死別的聲線；詳見 3a.2。Article 正文不顯示 `Staff:`、`Me:` 等角色前綴。
- **核心句訓練（2026-09-11 起）**：每篇必須有 `Survival Lines` 區塊，從 `vocabulary/core-phrases.json` 抽 5 句旅行核心句做倒數反射練習。清單與音檔是共用資產，**音檔不用每天重生**；細節見 3h.1。
- **必要產物**：必須產出完整 HTML、`article.mp3`、`s01.mp3` 到 `sNN.mp3`，並同步首頁、`profile.json`、`vocabulary/learning.json`、`vocabulary/core-phrases.json`。

---

### Step 3：規劃今日內容

根據讀取的資料，在腦中規劃好以下所有內容，**不要個別輸出檔案**，全部填入 Step 4 的 HTML 模板：

#### 3a. 任務與英文輸入
- 先選定一個出國旅遊的 `real-life mission`，任務必須能用 2–3 個可觀察條件驗收，例如「確認正確月台、找出發車時間、向工作人員問替代方案」。行前資訊任務也必須能指出它會支援哪一個真實旅程決策或現場行動。
- 為任務指定一種主要英文輸入：站牌、時刻表、地圖、菜單、訂房頁、搜尋結果、教學步驟、評論、規則、公告或短對話。
- Mission Brief 必須寫清楚：
  - 今天要完成的任務
  - 學習者要從英文輸入找出的 2–3 個資訊
  - 完成任務後要說出的 1 句 survival sentence
- Article 區塊改用「第一人稱任務英文素材」，可由旅客的現場反應、直接對話、公告加說明、搜尋結果加使用者反應組成；任務骨架預設用 `I / my`，並優先使用現在式或即將採取的行動，讓學習者可直接跟讀與套用。
- 公告、菜單、網站、app、訂房規則、時刻表及 Staff 的句子依真實情境保留自然的祈使句、第二人稱或其他必要人稱；不要把全文機械式改成 `I`，也不要再以固定第三人稱主角包住 mini dialogue。
- mini dialogue 在正文只顯示自然台詞，不顯示 `Staff:`、`Me:`、`Officer:` 等角色前綴；每個 `.sent` 以 `data-speaker="narrator"`、`data-speaker="traveler"` 或 `data-speaker="staff"` 保存角色，旁白使用 `narrator` 聲線。Role-play 可用中文「店員／你」提示回合。
- 英文素材目標 250–290 字、28–36 句，讓目前 `RATE = "-10%"` 的 `article.mp3` 落在 1 分 45 秒到 2 分 30 秒；每句最多 12 個字，避免複雜子句與被動語態（唯一例外見 3a.1 的聽力挑戰句）。若素材是公告或搜尋結果，可保留短標題、按鈕、價格、時間與規則原文。
- 文章切成二到三個容易跟讀的同一任務階段：① 到場與讀取資訊，② 開口確認與採取行動，③ 資訊改變、澄清或替代方案。對話優先使用旅途中可直接套用的日常口語，不拼接無關小故事。
- 讓 2–3 個目標語塊自然出現在 Article。需多練的語塊優先安排在 Role-play 與 Context Recall，換個人物、地點或目的再用一次。今日新單字仍維持正好 3 個。

**2026-11-13 回饋｜下一篇試行**

- 開頭用一兩句 A2 英文交代旅客為什麼想完成這件事。安排一個會影響下一步的小變化，結尾交代旅客做了什麼，以及原本的目的是否達成。例如想在市場收攤前買到麵包，眼前的電車卻開往另一個方向。
- 逐輪檢查問答。旅客只有在沒聽清楚、資訊改變，或眼前有新的決定要做時才追問。資訊已足夠時，讓人物接著行動。保留有情境理由的聽力澄清。
- 若對話只能靠重問來增加篇幅，先重想情境。Role-play 用相近但不同的情境練同一句型，Context Recall 再讓學習者從中文情境自己說出來。
- 每篇至少出現：
  - 1 句可直接套用在旅行 / 外出互動的英文
  - 1 個可在網頁、app、地圖、菜單或公告中辨識的資訊說法
  - 1 段 2–4 句的 mini dialogue
  - 1 句處理聽不懂、資訊改變或需要澄清的 repair sentence
- 旅行開口日優先訓練問路、確認、求助、改變安排；旅行資訊日優先訓練搜尋字串、標題、摘要、步驟、限制與下一步；整合日必須先查旅行資料再開口。
- 每篇文章完成後要能回答：「這篇會讓學習者在什麼真實場景多做對一件事？」若回答不清楚，換題材。
- 難度標準：至少 90% 使用 A1–A2 高頻字；今日 3 個新單字與 2–3 個複習字以外，不刻意加入低回報生詞。
- **融入複習單字**：從 3e 的到期複習單字中挑選 2–3 個，自然放入任務素材，並用 `review-word` class 標記；不要為了故事連貫硬塞。
- 在腦中將英文素材分成個別句子，按順序編號 S1、S2、S3，記下純文字版本，供 HTML 與音檔使用。

#### 文章合理性與通順審查（2026-11-05 使用者指定）

Article 完稿後、生成音檔前，必須以學習者視角從頭通讀整篇，逐項完成下列內容審查。發現問題先修改，再通讀確認。

- **因果與解法**：問題、採取的行動與結果要接得起來。解法必須能處理前文問題，新需求須交代原因。例如插座沒電時可借行動電源暫時充電，轉接頭只能處理插頭規格不合，不能解決插座沒有供電。
- **時間、空間與人物**：確認每段發生的地點、時間與說話者。電話轉面談、移動地點或換人時，要有自然的轉場與必要的身分交代。例如下樓見接待員時先報房號，說明剛才通過電話。
- **對話承接**：每個回答須回應上一句，每個新問題須有情境理由。代名詞指涉要清楚，人物只能依已知資訊作答，不能忽然知道尚未交代的事情。
- **試行檢查**：讀完開頭能說出旅客想達成什麼，讀完結尾知道結果。圈出意思相近的問句，逐一確認追問理由。若刪掉問答後，人物掌握的資訊與下一步都相同，通常可刪或合併。交付時記下本篇如何安排目標語塊的跨情境練習。
- **條件與結果一致**：核對物品用途、價格、時間、地點與限制，確認結尾確實完成原定任務，必要條件都有交代。
- **英文自然通順**：檢查句子、搭配、語氣與段落銜接是否符合真實場景及 A2 程度。今日單字、目標語塊與複習字都要自然融入，遇到硬塞情節時應調整內容或選詞。
- **全頁一致**：Article 修正後，同步核對 Mission、英文輸入、New Words 例句、Key Phrases、Quiz、Role-play、Context Recall 與對應學習資料。已生成的音檔須更新並重新驗證文字及角色對照。

此項是每次產出的必要內容審查。`validate_daily.py` 的格式、資料與音檔檢查通過，不能取代上述逐項通讀。交付時簡短記錄實際完成的內容審查與修正。

#### 3a.1 自然口語規則（2026-09-11 起）

這一節的目的是讓 Article 從「學習課文」變回「真人講話」。三條規則都必須同時滿足。

**A. 縮寫（強制）**

- `traveler` 與 `staff` 的每一句台詞，只要語法允許就用縮寫：`I'm`、`it's`、`that's`、`don't`、`doesn't`、`can't`、`isn't`、`won't`、`I'll`、`we'll`、`there's`、`here's`、`we've got`、`I've got`、`let's`、`till`。
- `narrator` 同樣使用縮寫，**唯一例外**是直接引用公告、規則、按鈕、標籤原文的句子——那些保留書面完整型，因為真實告示本來就這樣寫。
- 只有在需要語氣強調時才刻意寫完整型（例如 `I did not order this.`），每篇最多 1 處，並且要是刻意的。
- 理由：學習者回報的聽力卡點主要在縮讀。教材若全用完整型，等於完全沒有訓練到最常聽漏的部分；縮寫不增加資訊量與生詞量，只改變表面形式。

**B. 對話比例（強制）**

- 對話句（`data-speaker` 為 `traveler` 或 `staff`）至少佔全篇句數 **60%**，建議 60–70%；旁白最多 40%。
- 旁白只能用於三種功能：① 開場一到兩句交代情境與任務動機；② 階段切換一句；③ 結尾一句收束任務結果。
- **禁止用旁白逐條唸出 Mission input snippet 已經呈現的資訊。** 價格、時間、規則、步驟一律改由對話帶出：旅客唸出來確認，或工作人員講出來。
  - 反例：`The page says drivers reply within twenty-four hours.`
  - 正例（旅客確認）：`It says drivers reply within 24 hours, right?`
  - 正例（工作人員）：`The driver's got 24 hours to get back to you.`
- 禁止連續 4 句以上的 `I + 動詞` 旁白流水帳。
- 理由：旁白句在真實生活中永遠不會說出口。跟讀與背誦的時間應該花在可以拿去用的句子上。

**C. 工作人員語域（強制）**

- `staff` 台詞要像真實服務業口語，優先使用 `there's` / `we've got` / `Let me check` / `Let me see` / `Sure` / `Of course` / `No problem` / `Sorry about that` / `Actually` / `So` / `Yeah`。
  - 反例：`Grey and green are in stock in large.`
  - 正例：`We've got grey and green in a large.`
  - 反例：`I found a black phone on the back seat.`
  - 正例：`Yeah, there's a black phone in the back.`
- 每篇必須有 **正好 1 處聽力挑戰句**：把關鍵資訊藏在句中而不是單獨成句，長度可放寬到 14 字。
- 這句挑戰句之後**必須緊接**：① 旅客的 repair 句，② 工作人員用 **10 字以內**的簡短重述。這樣 repair sentence 才真的有存在必要，學習者也不會卡死。
  - 例：
    - staff：`Indoor's not free till seven, but six forty-five works if you want.`（14 字，挑戰）
    - traveler：`Sorry, what time did you say?`（repair）
    - staff：`Six forty-five, or seven for indoor.`（8 字，簡短重述）
- 仍維持 A2 可懂：不使用俚語、不使用少見片語動詞、不增加生詞。挑戰只來自語速與結構，不來自字彙。

**D. 動詞優先選日常口語片語（強制）**

- 同一個意思有「標準單動詞」與「日常口語片語」兩種說法時，**一律選片語**：

| 不要用 | 改用 |
|---|---|
| `finish work` | `get off work` |
| `bring it to my hotel` | `drop it off at my hotel` |
| `collect` / `retrieve` | `pick it up` |
| `return it to the shop` | `take it back` |
| `board the bus` | `get on the bus` |
| `depart` | `leave` / `head out` |

- 理由：這些片語是母語人士日常對話的預設說法，而且**片語比單字更容易跨情境轉移**（`drop off` 可用於行李、包裹、小孩、租車）。
- 但**不要為了口語而選少見俚語**。片語必須是 A2 學習者查得到、聽得懂、明天就用得上的高頻組合；不確定的搭配要用可靠學習字典或語料例句確認，不能只因為「聽起來比較口語」就採用。
- 選到的片語若符合 3c 的類型需求，優先納入當天的 Key Phrases。

**與難度的關係**

A 與 C 會讓聽力表面難度上升，這是刻意的：學習者原本就聽不懂真實語速下的縮讀與服務業口語。但難度只能來自「真實形式」，不能來自資訊密度或生詞量——今日新字仍是正好 3 個，句子仍以短句為主，挑戰句每篇只有一句且後面一定有簡短重述。

---

#### 3a.2 角色與聲線（唯一事實來源：`assets/voices.json`）

**2026-10-15 生效更新，優先於下方歷史範例與 Step 5：** 使用者指定「先用原本的，若失敗再用 Kokoro」。每次產出都先測 edge_tts，不得直接沿用上一日的故障結論。voices.json 的 defaultProvider=edge、fallbackProviders=[kokoro] 記錄順序；此為 Agent 產出流程規範，現有 generate_daily_kokoro.py 是明確指定的備援入口，不會自動探測或切換。

1. 取當篇 narrator／traveler／staff 各一個短句（有 companion 時也測），使用 roles.voice 與 providers.edge.rate 生成暫存音檔，並實際解碼。遇 sandbox 網路限制先以適當權限重試；仍 403、逾時或無音訊則記錄錯誤並切換 Kokoro。
2. edge 測試成功才走下方 Step 5 的多聲線生成；完整產物必須驗收。若途中失敗，整篇 article.mp3 與 sNN.mp3 都改用 Kokoro，避免宣告與音檔混雜。
3. Kokoro 備援讀 roles.kokoroVoice、providers.kokoro.speed；執行 `.venv-tts/bin/python scripts/generate_daily_kokoro.py [日期]`，安裝見 scripts/KOKORO.md。不要在腳本寫死聲線。
4. 新頁 head 必須宣告實際的 audio-provider（edge 或 kokoro），voice-map 讀取該 provider 對應聲線。edge=roles.voice，kokoro=roles.kokoroVoice；Kokoro 生成器直接讀 HTML 的逐句文字與 speaker。

角色唯一性、全文 105–150 秒、正式驗證皆不變。2026-10-13 使用者回饋句子接續太黏，Kokoro 句間停頓改為同角色 0.15／換人 0.25／段落切換 0.4 秒，由 providers.kokoro.pauses 讀取；逐句音檔不加額外停頓。此更新優先於下方舊 edge 停頓範例。舊每日頁與共用 `assets/core/*.mp3` 保留原音，不批次重生；無 provider meta 的歷史頁依 edge 驗證。


**產出音檔前必須先讀 `assets/voices.json`，並以該檔的 `roles` 為準。** 不可在 TTS 腳本裡自行寫死聲線，也不可自行新增角色名稱。

| `data-speaker` | 角色 | 聲線 | 用途 | 必用 |
|---|---|---|---|---|
| `narrator` | 旁白 | `en-US-JennyNeural`（女） | 場景、動作、心裡話；不是說出口的台詞 | 是 |
| `traveler` | 我（旅客） | `en-US-AriaNeural`（女） | 學習者要開口說的每一句 | 是 |
| `staff` | 對方（服務方） | `en-US-GuyNeural`（男） | 站務員、店員、司機、櫃檯、客服等任務中要應對的人 | 是 |
| `companion` | 本篇第二個說話者 | `en-US-BrianNeural`（男） | 同行朋友，**或**第二個場景的另一位服務人員（例如先跟司機通話、再到櫃檯領件） | 否 |

**硬規則**

- **同一篇教材內，一個 role 只能代表一個人。** 不可用同一個 `staff` 同時演「朋友」和「司機」——那會讓兩個人共用一個聲音，學習者分不出誰在講話。
- 一篇最多 4 個聲線。
- 若某篇任務出現**第二個服務方**（例如先跟司機通話、再到失物招領櫃檯領件），第二個人必須用 `companion`，**不可讓兩個人共用 `staff`**。旁白仍要在切換前點名（例如 `The next morning I go to the office.`），讓學習者知道換場景、換人了。
- `companion` 有兩種用途，一篇只能擇一：
  - **同行者**：把「旁白唸資訊」轉成對話（見 3a.1 規則 B）。研究、查資料、討論選項的場景優先讓同行者出場。
  - **第二個服務人員**：支援跨場景任務（電話 → 現場、櫃檯 → 另一個窗口）。
- 若某篇同時需要同行朋友**和**第二個服務方（等於 5 個說話者），超出 4 聲線上限，必須重構情境把說話者壓到 4 個以內，不可新增第五個角色。
- 不需要第二個說話者時就不要硬加角色。
- 要更換聲線或新增角色：先改 `assets/voices.json`，再同步本表與 `AGENTS.md`，最後才改腳本。
- 產出的 `index.html` 的 `<head>` 必須有 `<meta name="voice-map" content="role=voice;...">`，只列本篇用到的角色，內容與 `assets/voices.json` 一致。驗證腳本會交叉比對，用錯聲線會直接報錯。

---

#### 3b. 學習單字（3 個）
- 2026-12-15 起，先從當天任務列出跨場景可用的候選字，執行 `python3 scripts/oxford.py street drop spot "side entrance"`（換成候選字）。檢查詞頭、級別、是否已收錄及近期比例。排除 `vocabulary/learning.json` 和 `vocabulary/known.json` 已收錄的詞頭。使用者明確表示已認識的字可記入後者的 `words` 字串陣列，無須建立虛構複習紀錄。
- 每天 3 個不同新詞頭。第一個優先 A1–A2，第二個優先 A2–B1，第三個選核心字或旅途中必要的情境字。新制最近 30 篇核心字比例目標 80%，不足 30 篇按實際篇數。低於目標時優先選 3 個核心字。比例是規劃目標，`validate_daily.py` 硬性檢查每日最少 2 個核心字且其中至少 1 個 A1–A2、排除舊字及已知字，並核對當日 SRS。
- New Words 標示 Oxford 詞頭級別或「情境字」。例句要對應當天用法，主動字在 Role-play 或 Context Recall 練習。保留公告與真實搭配，片語可放 Key Phrases，不拆成多個字灌入進度。
- 依美式 Oxford 3000 分級 PDF 建立 `vocabulary/oxford3000.json` 查詢索引（來源與校驗值見檔頭）。合併同形詞，按最低級別統計 2,980 個詞頭，級別不代表所有詞義。優先用原形收錄，變化形只按 forms 明確對照，勿自動拆片語或猜字尾。需要補對照時修改 `scripts/import_oxford.py` 並依檔頭指令重建，日常使用不必下載或安裝套件。首頁自動依 SRS、已知清單及索引計算去重涵蓋數；熟練沿用 reviewCount ≥ 7。
- 不能與 learning.json 中已有的重複
- 驗證器目前要求每頁正好 3 個新字；先維持此格式，但三個字都必須能支援任務、對話或資訊判讀。
- 優先選「今天或近期真的用得到」的高頻生活字，不要選故事專用、過度書面、偏冷門或只適用單一情境的字。
- 單字應能直接支援任務，例如 `platform`、`available`、`change`、`receipt`、`nearby`、`follow`；若一個字只在故事中有用，應換成更高轉移性的字。
- 旅行題材優先選交通、地點、時間、價格、票務、求助與問題處理字；網路題材優先選標題、步驟、限制、搜尋、結果與設定字。
- 規劃時先判斷學習模式，但目前不新增 `learning.json` 欄位：
  - **Productive / 主動使用**：高頻、能直接服務任務的字，後續要在片語、Role-play 或 Context Recall 中讓學習者產出。
  - **Receptive / 辨識理解**：較低頻但看公告、規則或搜尋結果時必要的字，先要求從上下文辨識，不強迫當天自由造句。
- 每個單字包含：詞性、中文意思、例句；例句必須示範一個自然搭配或短句框架，不可只把單字孤立塞進句子。
- 字源、隱喻、語義網絡與語氣差異是選用提示，不是每日必備區塊；只有能降低混淆、幫助轉移且已確認正確時才加入 Learning Tips 或片語說明，一天最多 1 點。

#### 3c. 重要片語（5–8 個）
從文章中挑出重要的**詞塊/片語**，分成以下三類（每類至少 1 個）：
- **Phrasal Verb**（動詞片語）：例如 `go through`、`take out`、`check in`
- **Collocation**（固定搭配）：例如 `miss a flight`、`heavy rain`、`make a reservation`
- **Fixed Expression**（慣用語/固定表達）：例如 `on time`、`in a hurry`、`grab a bite`

- **片語選擇原則**：
  - 優先選學習者明天就可能碰到或說出口的日常片語
  - 片語要偏「整塊記憶」有價值的組合，不要把太普通、無學習價值的字硬切成片語
  - 旅行任務優先選問路、交通、入住、轉乘、票務、點餐與問題處理說法
  - 資訊任務優先選搜尋、查看結果、比較選項、遵循步驟、確認限制的說法
  - 每天至少 2 個片語要明顯支援「旅行可說」或「查資料可懂 / 可搜」，避免全部只是一般敘事片語
  - 依 3a.1 規則 D，若文章用到 `get off work`、`drop off`、`pick up`、`take back` 這類取代標準單動詞的口語片語，優先把它們列進 Key Phrases

每個片語包含：完整片語、**類型**（Phrasal Verb / Collocation / Fixed Expression）、中文意思、在文章中的用法說明。若有容易受中文直譯影響的錯誤，可補一個短對比，例如 `hang up the phone`，不是 `cut the phone`；每篇最多 1 個，避免變成糾錯清單。

#### 3c.1 今日目標語塊（從 Key Phrases 選 2–3 個）
- 至少 1 個是學習者可直接說出口的 survival / repair / confirmation chunk；至少 1 個是在公告、網頁、app、菜單、地圖或搜尋結果中可辨識的 information chunk。兩者可以是同一個語塊，但每天仍需選滿 2–3 個。
- 每個目標語塊都必須出現在 Article 與 Key Phrases，並在 Role-play 的 `You` 回合讓學習者說出，也在 Context Recall 至少出現 1 題。
- 至少 1 個目標語塊要在 Context Recall 換到不同人物、地點或目的，測試跨情境轉移，而不是逐字重抄文章。
- 可依句子自然變化時態、單複數或代名詞；核心搭配不可被拆散或換成不自然說法。
- 目標語塊是當日內容設計標記，目前不新增獨立 UI、JSON schema 或片語 SRS。
- AI 可用來產生 A2 例句與換情境草稿；不確定的搭配、介系詞或語氣必須再用可靠學習字典或語料例句確認，不能只因 AI 生成就採用。

#### 3d. 測驗（3 題）
- Q1：英文輸入理解題（四選一），測時間、地點、價格、限制或下一步
- Q2：預設為自然搭配或情境用法題（四選一），讓學習者選出適合的目標語塊；只有當天有重要但只需辨識的 receptive word 時，才改為單字 / 片語意思題。不要考脫離任務的文法術語。
- Q3：任務反應題（四選一），測旅行時怎麼說、如何澄清、看到英文資訊時下一步怎麼做
- 含正確答案標記

#### 3e. 複習單字（Spaced Repetition）
- 從 learning.json 取出 `nextReview` <= 今天日期的單字（代表到期需複習）
- **排除** `reviewCount >= 7` 的單字（視為已掌握，不再安排複習）
- 計算每個單字的狀態：`nextReview == 今天` → 今天複習；`nextReview < 今天` → 逾期 N 天
- **不設上限**：所有到期單字全部顯示，一個都不省略
- 若今天沒有到期單字，顯示下一個最快到期的單字名稱及剩餘天數（同樣排除 reviewCount >= 7）
- 若 learning.json 完全沒有任何單字，顯示第一天提示訊息

#### 3f. Review Quiz（主動回憶測驗）
- 若今天有到期複習單字（3e 中找到的），為**每個**到期單字出一題
- 題型：顯示**中文意思**，讓學習者從 4 個選項中選出正確的英文單字
- 每題 4 個選項：1 個正確答案 + 3 個干擾選項（從 learning.json 其他單字中隨機選 3 個，盡量選詞性相近的）
- 選項**隨機排列**（正確答案不要固定在同一個位置）
- 若今天沒有到期複習單字，顯示提示訊息（無需題目）
- 不可放入今天的新單字，也不可改成只測今日目標語塊；若 learning.json 的例句本來含有自然搭配，挖空後保留其餘搭配線索即可。

#### 3g. Learning Tips
- 1–2 句針對今日主題的繁體中文學習建議
- 建議內容不要只說「多聽多念」；要優先指出：
  - 今天哪一句最值得直接背起來拿去用
  - 今天哪個字 / 片語在看英文資訊時特別有用
- 今天的任務成功條件是什麼，以及遇到資訊改變時應先問哪一句
- 明確指出今天 2–3 個目標語塊中，哪一句要主動說出、哪一個主要用於看懂資訊；不額外堆疊大量字源或抽象語言學說明。

#### 3h. 橋接訓練（Speaking Bridge）
- 從 learning.json 中篩選 `dateAdded` 在 **2–7 天前**的單字（最多取 4 個，優先選 reviewCount 較低的，即較不熟悉的）
- ⚠️ **絕對不能使用今天加入的新單字**（短期記憶效應會讓學習者以為自己會，但其實只是當天記憶）
- 若 2–7 天前無足夠單字（例如剛開始學習不到 2 天），HTML 顯示「學習天數不足」提示訊息
- 為每個單字準備兩層練習：
  - **Lv.1 重組＋填空（合併）**：將 `exampleSentence` 的單字打亂順序，並將目標單字替換成 `____`，以 ` / ` 分隔顯示（若為複數形如 errands，保留 `____s`）。學習者需同時想出單字並排列正確語序。**在亂序單字上方顯示該句的中文翻譯**（用 `bridge-zh-prompt` class，格式：「中文翻譯」）
  - **Lv.2 中翻英（新情境）**：設計一個**與 exampleSentence 不同**的中文情境句，讓學習者用同一個單字自由生產英文，搭配參考答案。目的是讓 Lv.2 對 Lv.1 的答案無提示效果
- Lv.2 新情境若可選，優先偏向旅行口說、問路、購物、搭車、看資訊、確認流程，而不是再次落回房間整理 / 清潔
- Speaking Bridge 的 Lv.2 不可只換名詞；必須改變人物、地點或目的，讓學習者真的重新組織句子
- Lv.1 與 Lv.2 的完整答案都應讓目標單字位於自然搭配或可重用短句框架中，避免只測單字能否孤立填入。
- 計算每個單字距今幾天（today − dateAdded），顯示在標題旁（例如「3 天前」）

#### 3h.1 核心句訓練（Survival Lines）

**目的**：把旅行最高頻的「反射句」練到不用想就說得出來。這一區跟 Context Recall 的分工是：

| | Context Recall | Survival Lines |
|---|---|---|
| 題目來源 | 當天文章的句子 | 固定清單 `vocabulary/core-phrases.json` |
| 週期 | 一次性，當天測 | 跨天循環，長期累積 |
| 測什麼 | 今天學到沒 | **反射夠不夠快** |
| 機制 | 自己控速 | **倒數計時，時間到才顯示答案** |

**頁面位置**：Speaking Bridge 之後、Role-play 之前（先練反射 → 再實戰對打）。

**選句規則**（每天 5 句，`dailyCount` 可在 JSON 調整）

1. 只從 `activateOn <= 今天` 的句子中挑；第二批句子設有較晚的 `activateOn`，時間到會自動加入輪替，**不需要人工開啟**。
2. 排序：`nextReview <= 今天`（SRS 到期）優先 → 其次 `lastUsedOn` 最舊 → 其次 `useCount` 最少。
3. 框架句（`frame` 非 null，例如 `Can I have ..., please?`）有多個 `variants`，用 `useCount % len(variants)` 決定今天用哪個情境，讓同一個句型輪流換受詞。
4. 選完後把選中句子的 `lastUsedOn` 設為今天、`useCount` +1，寫回 JSON。

**選句一律用 repo 內的腳本，不要自己重寫邏輯：**

```bash
python3 scripts/pick_core_phrases.py [日期]            # 預覽，不寫檔
python3 scripts/pick_core_phrases.py [日期] --commit   # 標記 lastUsedOn / useCount 並寫回
```

輸出是 `[{id, zh, en, audio}]` 的 JSON，可直接填入頁面的 `window.CORE_LINES`。

**音檔**

- 全部存在 `assets/core/<id>-<變化序號>.mp3`，聲線用 `assets/voices.json` 的 `traveler`（學習者要說的句子）。
- **一次性生成，之後每天都不用重做**；只有新增句子或改寫句子時才補生成。

**頁面需要的東西**

- `<div class="card">` 標題必須是 `🗣️ Survival Lines`（驗證腳本會找這個區塊）。
- 容器 `id="core-drill"`，內含 `core-position`、`core-prompt`、`core-count`、`core-start`、`core-reveal`、`core-answer`、`core-rating`、`core-next`、`core-progress`、`core-sync-btn`、`core-result` 這些 id。
- `window.CORE_LINES = [{id, zh, en, audio}]`（注意要掛在 `window`，用 `const` 不會生效）。
- 引入 `<script src="../../assets/core-drill.js"></script>`，且必須排在設定 `CORE_LINES` 的 inline script **之後**或同頁任意位置皆可（初始化綁在 `DOMContentLoaded`）。
- 對應 CSS 已併入每日頁的 `<style>`；以前一天頁面為模板時會自動帶過來。

**邊界**

- 核心句**不佔今日 3 個新字的額度**，也**不強制進 Key Phrases**（避免擠掉當天任務真正需要的片語）。
- SRS 沿用 `assets/sentence-srs.js` 的引擎，只把 `filePath` 換成 `vocabulary/core-phrases.json`、間隔換成 `[1,2,4,7,14,30,60]`（反射句要比一般句子更常回來）。
- 倒數預設 5 秒，學習者可在頁面切 3 / 5 / 8 秒。**不要把預設改成 3 秒**：A2 從零產出一整句需要的時間比 Pimsleur 原始設計（聽完再回想）更長，3 秒會變成每題都失敗。

---

#### 3i. 情境提取（Context Recall）
- 每篇正式教材必須加入 `Context Recall` 區塊，放在 Speaking Bridge 與 Role-play 後、Learning Tips 前。
- 目的：訓練「看到中文情境 → 從記憶提取英文」；這比辨識或選擇題更接近真實開口。
- 每篇至少 8 題，建議 8–10 題；題目必須短、真實、可開口。
- 題目來源至少包含：
  - 今天的 survival sentence / mini dialogue 可直接套用句，至少 2 題。
  - 今天英文輸入中的公告、路線、標題、步驟、價格、規則或搜尋結果，至少 2 題。
  - 今天 Role-play 的資訊改變、澄清或替代方案，至少 2 題。
  - 2–7 天前或 Review Words 中適合拿來生產句子的舊單字 / 片語，至少 2 題。
- 題目不得全部依賴同一篇素材；至少 2 題要把今天的句型轉移到不同的旅行或網路情境。
- 每個今日目標語塊至少安排 1 題中文情境到英文的提取；其中至少 1 個目標語塊要出現在跨情境轉移題。
- 題型分三層：
  - **Lv.1 有提示**：中文情境 + 少量英文句型提示，例如 `Should I ... now?`
  - **Lv.2 無提示**：只給中文情境，學習者先自己說，再點參考答案。
  - **Lv.3 自由應答**：給真實情境，允許多種英文答案；參考答案可用 `/` 分隔。
- 參考答案應維持 A2、短句、自然口語；允許多答案，不追求唯一標準答案。
- 每題都必須有穩定 `data-sentence-id`，格式建議為 `YYYY-MM-DD-short-kebab-answer`。
- 每題都必須同步寫入或更新 `vocabulary/sentences.json`，作為句子 / 情境 SRS 的 source of truth。
- 每題都必須提供自評按鈕：`想起來`、`有提示才想起來`、`想不起來`，讓學習者完成後可同步句子 SRS。
- 句子 SRS 評分規則：
  - `remembered`：`reviewCount + 1`，依 `[1,3,7,14,30,60,90]` 天間隔排下次複習。
  - `hinted`：`reviewCount` 不增加，隔天再複習。
  - `forgot`：`reviewCount = 0`，隔天再複習。

#### 3j. 能力標記（Ability Map）
- 每篇正式教材必須標記今日訓練能力，並在 Step 6 更新 `ability_map.json`。
- 可用能力 ID 固定為：
  - `travelSpeaking`：旅行 / 外出開口、問路、確認、求助
  - `publicEnglish`：公共場所英文標示、交通、票務、告示
  - `onlineReading`：手機、網頁、app、搜尋結果、貼文中的英文資訊判讀
  - `dailyResponse`：日常短句反應、不確定、選擇、等待、求助、確認
- 每篇至少選 1–2 個 `primary` 能力，並可選 0–2 個 `secondary` 能力。
- 能力標記必須有 evidence：列出任務成功條件，以及 2–4 個今天素材、Role-play 或 Context Recall 中的實際句子 / 片語 / 資訊線索。

#### 3k. 任務資料記錄
- 任務型教材不更新 `.ai/serial-story/CONTINUITY_LOG.md`，也不新增 episode、角色或劇情伏筆。
- 在 `ability_map.json` 的 session evidence 中記錄：今日任務、主要英文輸入、成功條件與 2–4 個能力證據。
- 在 `vocabulary/sentences.json` 中記錄每一題 Context Recall，讓任務句型和跨情境提取可以進入句子 SRS。
- 若使用者明確要求續寫小說，才切換到 serial story 流程；該次完成後將內容視為獨立的小說工作，不改變每日 `mission-based` 預設。

---

#### 3l. 句型拆解與 Sentence Matrix（自 2026-12-28 起）

1. 規劃前同步 `vocabulary/patterns.json`。精選正好兩個旅客能說出口的高頻句型，連結當天目標語塊、Article 和 Role-play，Context Recall 至少一次跨情境。兩個是練習數量，已收錄的結構沿用穩定 id 與進度。優先用已知字、複習字與今日詞，不為矩陣增加新字負擔。
2. Step 4a 的每個隱藏面板在原翻譯、完整學習提示後，加入下方拆解。按原句順序逐一標出主詞、動詞、受詞、補語、修飾成分等實際作用。縮寫可合併標示，複句涵蓋前後子句，固定語整組說明。每個片段用一個 `.mx-part`，英文以空格串回後須等於原句。附一條可套用公式與至少一個自然的中英替換例句。拆解不放入 `.sent` 或音檔。

```html
<span class="mx-analysis"><strong>句型拆解</strong>
  <span class="mx-parts"><span class="mx-part"><small>主詞</small><b lang="en">I</b></span><span class="mx-part"><small>動詞</small><b lang="en">agree.</b></span></span>
  <span class="mx-rule">主詞 + agree</span><span class="mx-example">換句說說看　We agree. 我們同意。</span>
</span>
```

3. 以 Day 180 為範本，在 head 引入 `../../assets/matrix.css`，在 `sentence-srs.js` 和面板之後載入 `../../assets/matrix.js`。在 Survival Lines 與 Role-play 之間放下列區塊，替換兩個 id，Article 提示加上 #matrix 連結。

```html
<section class="card" id="matrix" data-patterns="try-on-size,come-in-option">
  <div class="card-title">句型矩陣 · Sentence Matrix</div>
  <p>先換一格，跟著唸一次。再看中文，試著在 5 秒內說出英文。</p>
  <div id="mx-practice">載入句型中…</div>
</section>
```

4. 新句型在 patterns.json 的 items 追加 id、title、firstSeen、end（標點）、zh（例如「我可以試穿{3}的{1}嗎？」）、columns。四欄各為 `[功能標籤, [英文, 中文], …]`，欄位索引從 0 起。至少兩欄各四種不同選項，其餘可固定一種或提供四種。每個可換欄都要在 zh 使用對應索引。逐一核對主動詞一致、代名詞位置、搭配、數量、語序和情境，所有組合中英文都要自然。共用句型保留原矩陣，跨情境變化放在當天例句與對話。
5. 新項目的 nextReview 設為當天，reviewCount 為 0，lastReviewedDate 和 lastRating 為 null。產出不代評、不重設舊資料。瀏覽器按實際日期載入全部到期句型，獨立於當日精選、單字與 Context Recall。倒數五秒後才顯示參考答案，當日到期首評生效。沿用 SentenceSrs，自己說出來按 1、3、7、14、30、60、90 天遞增，需要提示保級、想不起來歸零，後兩者隔日再練。先存本機，使用者按同步後以遠端最新版套用並寫回，失敗保留待同步評分。矩陣與五秒挑戰一律播放整句 MP3，不依賴裝置語音。
6. 新增或修改矩陣時，依正式語音順序執行 `.venv-tts/bin/python scripts/generate_matrix_audio.py 句型ID …`，Edge 失敗改加 `--provider kokoro`。聲線取自 voices.json 的 traveler。共用檔案存於 `assets/matrix/<id>/`，四位檔名依欄位從 1 起算，manifest.json 記錄每句原文。逐組核對文字、解碼與 Step 5a 停頓，瀏覽器實測播放時間前進、換格停播與五秒挑戰，連同 MP3 和 manifest 一起提交。舊句型未改免重生。
7. Step 7 驗收時跑每日驗證，另以手機測試換格、中英連動、五秒遮答、三種評分、重整保留、到期與同日防重複。同步測試用模擬 API，禁止寫入虛構進度。提交時包含新增句型資料，發布後檢查頁面、共用 JS、CSS 與 JSON 均可載入。

### Step 4：產生 index.html

將所有內容填入以下模板，寫入 `./daily/$TODAY/index.html`。

模板中需替換的部分用 `[佔位符]` 標示，請完整替換，不要保留佔位符文字。

#### 4a. Article 逐句中文與學習提示

後續正式教材沿用 [Day 168 的逐句提示](../../daily/2026-12-08/index.html#article-body)。每個 Article 句子都要有自己的中文與學習提示，初始載入和重新整理時一律收合。

**撰寫**

- 用完稿的正文逐句撰寫自然的繁體中文翻譯，保留原句的意思、口氣、指涉和任務資訊。
- 每句選 1–3 個值得帶走的重點，優先處理高頻片語、可套用句型、常見搭配或容易誤解的用法。以「英文重點＋一句中文說明」呈現，優先用當句的語境解釋。簡短句可只講一個語塊。
- 逐句從 A2 學習者的角度檢查前後半句。若一句含多個理解難點，分項講清楚，包含縮寫原形、句型接法、關鍵搭配與省略的指涉。簡單句可只講一點，複合句不可只解釋第一個片語。例如 `I'm a light sleeper, so I'd rather be farther away.` 要分別說明 `a light sleeper`（淺眠的人，可對照 `a heavy sleeper`）、`I'd rather + 動詞原形`（I would rather，委婉表示比較想……）和 `be farther away`（離得更遠，這裡指離電梯遠一點）。驗收時對照整句，確認讀完提示就能理解後半句及套用句型。
- 遇到初學者能聽出字面意思、卻可能不知道在當地指什麼的說法，逐句提示優先用一句中文說明具體所指。限於該情境能確定的資訊。例如英式咖啡館問 `white or brown?`，`brown` 指棕色麵包，可能是全麥麵包。若要明確說全麥麵包，可用 `wholemeal bread`。
- 介系詞等用法要寫明適用情境。Day 168 的 `on the plane` 可以說搭乘飛機、公車或火車時通常用 `on`，坐汽車或計程車時通常用 `in`。同句也可補 `I’d like to + 動詞` 和 `keep + 物品 + with me`。
- 改動正文後，重新核對同句翻譯和提示，再依語音產出與驗收流程同步音檔。

**HTML 與互動**

- 以 Day 168 已驗證的結構、CSS 和 `handleArticleClick` 為實作參考。下方基礎模板若缺少此功能，將這三部分整合進當天頁面，沿用現有的 Article、播放與查詞程式。翻譯與提示按當天正文重新撰寫。
- 保留原本 `.sent[data-idx][data-speaker]` 和 `.sent-btn`。把原英文和標色詞包在 `.sentence-text[lang="en"]`，後面放一個原生 `.sentence-note-toggle` 按鈕。按鈕提供箭頭及包含句序的無障礙名稱。
- 中文和提示放在緊接 `.sent` 的同層 `.sentence-note`，每句獨立一個面板。用 `sentence-note-N` 對應 `data-idx`，初始加 `hidden`。按鈕以 `aria-controls` 指向面板，`aria-expanded` 初始為 `false`，切換時與 `hidden` 同步。音檔生成與 manifest 使用的句子文字只取原英文。
- 點英文文字或箭頭切換該句。點喇叭照常播放，點標色單字或片語照常查詞。兩種操作都不切換說明。原生按鈕支援鍵盤 Enter／Space，重新載入後回到收合。

**HTML 模板：**

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <!-- 角色/聲線宣告：內容必須與 assets/voices.json 完全一致，只列本篇實際用到的角色。驗證腳本會交叉比對。 -->
  <meta name="voice-map" content="narrator=en-US-JennyNeural;traveler=en-US-AriaNeural;staff=en-US-GuyNeural" />
  <title>Daily English · [日期]</title>
  <style>
    :root {
      --bg: #f5f4ef; --card: #ffffff; --accent: #4f7cff; --accent2: #f0a500;
      --text: #1e1e2e; --muted: #6b7280; --border: #e5e7eb;
      --green: #22c55e; --red: #ef4444;
      --tag-bg: #eef2ff; --tag-text: #4f7cff; --highlight: #fffbeb;
      --phrase-bg: #f0fdf4; --phrase-border: #22c55e;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body { font-family: 'Georgia', serif; background: var(--bg); color: var(--text); min-height: 100vh; padding: 2rem 1rem 4rem; }
    .container { max-width: 720px; margin: 0 auto; display: flex; flex-direction: column; gap: 1.5rem; }

    /* Header */
    .header { text-align: center; padding: 2rem 1.5rem 1.5rem; background: var(--card); border-radius: 20px; box-shadow: 0 2px 12px rgba(0,0,0,.07); }
    .date-badge { display: inline-block; background: var(--tag-bg); color: var(--tag-text); font-family: sans-serif; font-size: .75rem; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; padding: .3rem .9rem; border-radius: 99px; margin-bottom: .9rem; }
    .header h1 { font-size: 1.6rem; font-weight: 700; line-height: 1.3; }
    .header h1 span { color: var(--accent); }
    .header .subtitle { margin-top: .4rem; font-size: .9rem; color: var(--muted); font-family: sans-serif; }

    /* Card */
    .card { background: var(--card); border-radius: 20px; padding: 1.8rem 2rem; box-shadow: 0 2px 12px rgba(0,0,0,.07); }
    .card-title { font-family: sans-serif; font-size: .75rem; font-weight: 700; letter-spacing: .1em; text-transform: uppercase; color: var(--muted); margin-bottom: 1.2rem; display: flex; align-items: center; gap: .5rem; }
    .card-title::after { content: ''; flex: 1; height: 1px; background: var(--border); }

    /* Player */
    .player-card { background: linear-gradient(135deg, #4f7cff 0%, #7c5cfc 100%); color: white; border-radius: 20px; padding: 1.6rem 2rem; box-shadow: 0 4px 20px rgba(79,124,255,.3); }
    .player-label { font-family: sans-serif; font-size: .75rem; font-weight: 700; letter-spacing: .1em; text-transform: uppercase; opacity: .75; margin-bottom: .6rem; }
    .player-title { font-size: 1.05rem; font-weight: 600; margin-bottom: 1.2rem; }
    audio { width: 100%; height: 40px; border-radius: 99px; }
    .player-controls { display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: .65rem; margin-top: .7rem; }
    .loop-btn { display: inline-flex; align-items: center; gap: .35rem; padding: .35rem .85rem; border: 1.5px solid rgba(255,255,255,.45); background: rgba(255,255,255,.15); color: white; border-radius: 99px; font-family: sans-serif; font-size: .78rem; font-weight: 600; cursor: pointer; transition: all .2s; }
    .loop-btn:hover { background: rgba(255,255,255,.25); }
    .loop-btn.active { background: rgba(255,255,255,.92); color: #4f7cff; border-color: transparent; }
    .speed-control { display: flex; align-items: center; gap: .45rem; font-family: sans-serif; }
    .speed-label { font-size: .76rem; font-weight: 700; opacity: .85; }
    .speed-group { display: inline-flex; gap: .2rem; padding: .2rem; border-radius: 99px; background: rgba(255,255,255,.15); }
    .speed-btn { min-width: 3rem; border: 0; border-radius: 99px; padding: .28rem .55rem; background: transparent; color: white; font-family: sans-serif; font-size: .76rem; font-weight: 700; cursor: pointer; }
    .speed-btn.active { background: white; color: var(--accent); }

    /* Article */
    .article-body { font-size: 1.05rem; line-height: 1.9; }
    .article-body p { margin-bottom: 1.1rem; }
    .article-body p:last-child { margin-bottom: 0; }
    .vocab-word { background: var(--highlight); border-bottom: 2px solid var(--accent2); padding: 0 2px; border-radius: 2px; font-weight: 700; cursor: pointer; transition: background .15s; }
    .vocab-word:hover { background: #fef3c7; }
    .phrase-chunk { background: var(--phrase-bg); border-bottom: 2px solid var(--phrase-border); padding: 0 2px; border-radius: 2px; cursor: pointer; transition: background .15s; }
    .phrase-chunk:hover { background: #dcfce7; }
    .review-word { background: #f3e8ff; border-bottom: 2px solid #a855f7; padding: 0 2px; border-radius: 2px; font-weight: 700; cursor: pointer; transition: background .15s; }
    .review-word:hover { background: #ede9fe; }

    /* Sentence playback */
    .sent { display: inline; }
    .sent-btn { display: inline-flex; align-items: center; justify-content: center; width: 18px; height: 18px; border-radius: 50%; background: none; border: 1.5px solid #c7d2fe; color: var(--accent); cursor: pointer; font-size: .55rem; vertical-align: middle; margin: 0 3px 0 0; flex-shrink: 0; transition: all .15s; padding: 0; line-height: 1; }
    .sent-btn:hover { border-color: var(--accent); background: var(--tag-bg); }
    .sent-btn.playing { background: var(--accent); border-color: var(--accent); color: white; }

    /* Popup */
    #word-popup { position: fixed; z-index: 9999; max-width: 300px; min-width: 220px; background: white; border-radius: 16px; box-shadow: 0 8px 32px rgba(0,0,0,.18); padding: 1.1rem 1.2rem 1rem; display: none; font-family: sans-serif; animation: popIn .15s ease; border: 1px solid var(--border); }
    @keyframes popIn { from { opacity:0; transform:translateY(6px) scale(.97); } to { opacity:1; transform:translateY(0) scale(1); } }
    #word-popup .pop-word { font-size: 1.1rem; font-weight: 700; margin-bottom: .25rem; display: flex; align-items: center; gap: .5rem; flex-wrap: wrap; }
    #word-popup .pop-badge { font-size: .7rem; font-weight: 700; padding: .15rem .5rem; border-radius: 4px; background: var(--tag-bg); color: var(--tag-text); white-space: nowrap; }
    #word-popup .pop-badge.vocab { background: #fffbeb; color: #92400e; }
    #word-popup .pop-badge.phrase { background: #f0fdf4; color: #166534; }
    #word-popup .pop-badge.review { background: #f3e8ff; color: #7e22ce; }
    #word-popup .pop-note { font-size: .82rem; color: var(--muted); line-height: 1.5; margin-top: .2rem; }
    #word-popup .pop-def { font-size: .85rem; color: var(--muted); line-height: 1.5; margin-top: .2rem; }
    #word-popup .pop-example { font-size: .82rem; color: var(--muted); font-style: italic; margin-top: .4rem; padding-top: .4rem; border-top: 1px solid var(--border); line-height: 1.5; }
    #word-popup .pop-loading { font-size: .85rem; color: var(--muted); display: flex; align-items: center; gap: .4rem; margin-top: .3rem; }
    #word-popup .pop-loading::before { content:''; width:12px; height:12px; border:2px solid var(--border); border-top-color:var(--accent); border-radius:50%; animation:spin .6s linear infinite; flex-shrink:0; }
    @keyframes spin { to { transform:rotate(360deg); } }
    #word-popup .pop-close { position:absolute; top:.5rem; right:.6rem; width:20px; height:20px; background:#f3f4f6; border:none; border-radius:50%; cursor:pointer; font-size:.7rem; color:var(--muted); display:flex; align-items:center; justify-content:center; }
    #word-popup .pop-close:hover { background:var(--border); }
    #word-popup .pop-type-badge { display:inline-block; font-size:.7rem; font-weight:700; padding:.15rem .5rem; border-radius:4px; background:#eff6ff; color:#1d4ed8; margin:.2rem 0 .35rem; }
    #word-popup .pop-zh-btn { margin-top:.6rem; padding:.35rem .85rem; background:var(--tag-bg); color:var(--accent); border:1.5px solid var(--accent); border-radius:8px; font-size:.82rem; font-weight:600; cursor:pointer; font-family:sans-serif; transition:all .15s; display:block; width:100%; text-align:center; }
    #word-popup .pop-zh-btn:hover { background:var(--accent); color:white; }
    #word-popup .pop-zh { font-size:.95rem; font-weight:700; margin-top:.5rem; color:#166534; padding:.4rem .6rem; background:#f0fdf4; border-radius:6px; }

    /* Review tags */
    .review-tag { display:inline-block; font-size:.7rem; font-weight:700; padding:.15rem .5rem; border-radius:99px; white-space:nowrap; }
    .review-tag.today { background:#fef3c7; color:#92400e; }
    .review-tag.overdue { background:#fef2f2; color:#991b1b; }
    .review-tag.upcoming { background:#f0fdf4; color:#166534; }

    /* Vocab table */
    .vocab-table { width: 100%; border-collapse: collapse; font-family: sans-serif; font-size: .88rem; }
    .vocab-table thead tr { background: var(--tag-bg); }
    .vocab-table th { text-align: left; padding: .6rem .9rem; font-weight: 700; color: var(--tag-text); font-size: .75rem; letter-spacing: .05em; text-transform: uppercase; }
    .vocab-table td { padding: .7rem .9rem; border-bottom: 1px solid var(--border); vertical-align: top; line-height: 1.5; }
    .vocab-table tr:last-child td { border-bottom: none; }
    .vocab-table tr:hover td { background: #fafafa; }
    .pos-badge { display:inline-block; background:#f3f4f6; color:var(--muted); font-size:.72rem; padding:.15rem .5rem; border-radius:4px; font-weight:600; }
    .zh-meaning { font-weight: 600; }
    .example-sent { color: var(--muted); font-style: italic; margin-top: .15rem; font-size: .83rem; }

    /* Phrase list */
    .phrase-list { display: flex; flex-direction: column; gap: .85rem; }
    .phrase-item { padding: .8rem 1rem; background: var(--phrase-bg); border-left: 3px solid var(--phrase-border); border-radius: 0 10px 10px 0; }
    .phrase-item .ph-text { font-weight: 700; font-size: .95rem; font-family: sans-serif; }
    .phrase-item .ph-zh { font-size: .88rem; color: #166534; margin-top: .2rem; }
    .phrase-item .ph-note { font-size: .82rem; color: var(--muted); margin-top: .25rem; font-style: italic; }

    /* Quiz */
    .quiz-q { margin-bottom: 1.6rem; }
    .quiz-q:last-child { margin-bottom: 0; }
    .quiz-question { font-size: 1rem; font-weight: 600; margin-bottom: .75rem; line-height: 1.5; }
    .quiz-options { display: flex; flex-direction: column; gap: .45rem; }
    .quiz-option { display: flex; align-items: center; gap: .7rem; padding: .65rem 1rem; border: 1.5px solid var(--border); border-radius: 10px; cursor: pointer; font-family: sans-serif; font-size: .9rem; transition: all .15s; background: white; }
    .quiz-option:hover { border-color: var(--accent); background: var(--tag-bg); }
    .quiz-option.correct { border-color: var(--green); background: #f0fdf4; color: #166534; font-weight: 600; }
    .quiz-option.wrong { border-color: var(--red); background: #fef2f2; color: #991b1b; }
    .opt-key { width:24px; height:24px; border-radius:6px; background:var(--tag-bg); color:var(--accent); font-weight:700; font-size:.8rem; display:flex; align-items:center; justify-content:center; flex-shrink:0; transition:all .15s; }
    .quiz-option.correct .opt-key { background: var(--green); color: white; }
    .quiz-option.wrong .opt-key { background: var(--red); color: white; }
    .answers-btn { margin-top: 1.2rem; padding: .65rem 1.4rem; background: var(--accent); color: white; border: none; border-radius: 10px; font-family: sans-serif; font-size: .88rem; font-weight: 600; cursor: pointer; }
    .answers-btn:hover { background: #3a66e0; }
    .answers-reveal { display: none; margin-top: 1rem; padding: .9rem 1.1rem; background: #f0fdf4; border: 1.5px solid #bbf7d0; border-radius: 10px; font-family: sans-serif; font-size: .9rem; color: #166534; font-weight: 600; }

    /* Tips */
    .tips-box { background: var(--highlight); border-left: 4px solid var(--accent2); border-radius: 0 12px 12px 0; padding: 1rem 1.2rem; font-family: sans-serif; font-size: .92rem; line-height: 1.7; color: #78350f; }

    /* Review */
    .review-msg { font-family: sans-serif; font-size: .95rem; color: var(--muted); text-align: center; padding: 1rem 0; }

    /* Legend */
    .legend { display: flex; gap: 1rem; font-family: sans-serif; font-size: .8rem; color: var(--muted); margin-bottom: 1rem; flex-wrap: wrap; }
    .legend-item { display: flex; align-items: center; gap: .35rem; }
    .legend-dot { width: 10px; height: 10px; border-radius: 2px; }
    .legend-dot.vocab { background: #fef3c7; border-bottom: 2px solid var(--accent2); }
    .legend-dot.review { background: #f3e8ff; border-bottom: 2px solid #a855f7; }
    .legend-dot.phrase { background: var(--phrase-bg); border-bottom: 2px solid var(--phrase-border); }
    .sentence-mode { display: inline-flex; align-items: center; gap: .45rem; }
    .sentence-mode-label { color: var(--accent); font-weight: 700; }
    .sentence-mode-group { display: inline-flex; align-items: center; gap: .2rem; padding: .2rem; background: var(--tag-bg); border-radius: 99px; }
    .sentence-mode-btn { border: none; background: transparent; color: var(--accent); border-radius: 99px; padding: .28rem .72rem; font-family: sans-serif; font-size: .76rem; font-weight: 700; cursor: pointer; transition: all .15s; }
    .sentence-mode-btn:hover { background: rgba(79,124,255,.12); }
    .sentence-mode-btn.active { background: var(--accent); color: white; }

    /* Active Recall Quiz */
    .rq-subtitle { font-family: sans-serif; font-size: .88rem; color: var(--muted); margin-bottom: 1.3rem; }
    .rq-item { margin-bottom: 1.5rem; padding-bottom: 1.5rem; border-bottom: 1px solid var(--border); }
    .rq-item:last-of-type { border-bottom: none; padding-bottom: 0; margin-bottom: 0; }
    .rq-zh { font-size: 1rem; font-weight: 700; margin-bottom: .6rem; }
    .rq-pos { font-size: .75rem; font-weight: 400; color: var(--muted); font-family: sans-serif; margin-left: .3rem; }
    .rq-hint { font-size: .85rem; color: var(--muted); font-style: italic; margin-bottom: .6rem; line-height: 1.5; }
    .rq-opts { display: grid; grid-template-columns: 1fr 1fr; gap: .45rem; }
    .rq-opt { padding: .6rem .8rem; border: 1.5px solid var(--border); border-radius: 10px; background: white; cursor: pointer; font-family: 'Georgia', serif; font-size: .88rem; transition: all .15s; text-align: left; }
    .rq-opt:hover:not([disabled]) { border-color: var(--accent); background: var(--tag-bg); }
    .rq-opt.selected { border-color: var(--accent); background: var(--tag-bg); font-weight: 700; }
    .rq-opt.correct { border-color: var(--green); background: #f0fdf4; color: #166534; font-weight: 700; }
    .rq-opt.wrong { border-color: var(--red); background: #fef2f2; color: #991b1b; font-weight: 700; }
    #rq-submit-btn { margin-top: 1.4rem; padding: .75rem 1.4rem; background: var(--accent); color: white; border: none; border-radius: 10px; font-family: sans-serif; font-size: .92rem; font-weight: 700; cursor: pointer; width: 100%; transition: background .15s; }
    #rq-submit-btn:hover:not([disabled]) { background: #3a66e0; }
    #rq-submit-btn:disabled { background: var(--muted); cursor: default; }
    #rq-result { margin-top: 1rem; padding: 1rem 1.2rem; border-radius: 10px; font-family: sans-serif; font-size: .9rem; line-height: 1.7; }
    #rq-result.success { background: #f0fdf4; border: 1.5px solid #bbf7d0; color: #166534; }
    #rq-result.partial { background: #fffbeb; border: 1.5px solid #fde68a; color: #92400e; }

    /* Speaking Bridge */
    .bridge-subtitle { font-family: sans-serif; font-size: .88rem; color: var(--muted); margin-bottom: 1.3rem; line-height: 1.6; }
    .bridge-item { border: 1.5px solid var(--border); border-radius: 14px; padding: 1.2rem 1.3rem; margin-bottom: 1.1rem; }
    .bridge-item:last-child { margin-bottom: 0; }
    .bridge-word-header { display: flex; align-items: center; gap: .5rem; margin-bottom: 1rem; flex-wrap: wrap; }
    .bridge-word { font-size: 1.05rem; font-weight: 700; font-family: 'Georgia', serif; }
    .bridge-word-zh { font-size: 1.05rem; font-weight: 700; font-family: sans-serif; color: #166534; }
    .bridge-day-badge { margin-left: auto; font-family: sans-serif; font-size: .72rem; font-weight: 700; padding: .15rem .55rem; border-radius: 99px; background: #fef3c7; color: #92400e; }
    .bridge-level { margin-bottom: .85rem; padding-bottom: .85rem; border-bottom: 1px dashed var(--border); }
    .bridge-level:last-child { margin-bottom: 0; padding-bottom: 0; border-bottom: none; }
    .bridge-level-label { font-family: sans-serif; font-size: .7rem; font-weight: 700; color: var(--accent); letter-spacing: .06em; text-transform: uppercase; margin-bottom: .45rem; }
    .bridge-sentence { font-size: .95rem; line-height: 1.75; margin-bottom: .5rem; }
    .bridge-blank { font-weight: 700; color: #9ca3af; letter-spacing: .12em; }
    .bridge-zh-prompt { font-family: sans-serif; font-size: .9rem; color: #166534; background: #f0fdf4; padding: .4rem .75rem; border-radius: 8px; margin-bottom: .5rem; line-height: 1.65; }
    .bridge-scramble { font-family: sans-serif; font-size: .86rem; color: var(--muted); background: #f3f4f6; padding: .45rem .8rem; border-radius: 8px; margin-bottom: .5rem; line-height: 1.85; word-break: break-word; }
    .bridge-reveal-btn { padding: .38rem 1rem; border: 1.5px solid var(--accent); color: var(--accent); background: white; border-radius: 8px; font-family: sans-serif; font-size: .82rem; font-weight: 600; cursor: pointer; transition: all .15s; }
    .bridge-reveal-btn:hover { background: var(--accent); color: white; }
    .bridge-answer { margin-top: .5rem; padding: .5rem .85rem; background: var(--tag-bg); border-radius: 8px; font-size: .9rem; font-weight: 600; color: var(--accent); font-family: sans-serif; line-height: 1.6; }
    .bridge-none { font-family: sans-serif; font-size: .92rem; color: var(--muted); text-align: center; padding: .8rem 0; }

    /* Context Recall */
    .context-subtitle { font-family: sans-serif; font-size: .88rem; color: var(--muted); margin-bottom: 1rem; line-height: 1.6; }
    .context-list { display: grid; gap: .85rem; font-family: sans-serif; }
    .context-item { border: 1.5px solid var(--border); border-radius: 14px; padding: 1rem 1.1rem; background: #fff; }
    .context-top { display: flex; align-items: center; justify-content: space-between; gap: .7rem; margin-bottom: .55rem; }
    .context-level { display: inline-flex; border-radius: 99px; padding: .18rem .55rem; background: var(--tag-bg); color: var(--accent); font-size: .7rem; font-weight: 800; white-space: nowrap; }
    .context-prompt { color: var(--text); font-size: .95rem; font-weight: 800; line-height: 1.55; }
    .context-hint { color: var(--muted); font-size: .82rem; line-height: 1.45; margin-bottom: .65rem; }
    .context-answer { margin-top: .55rem; padding: .65rem .8rem; background: #f8fafc; border-left: 4px solid var(--accent); border-radius: 0 10px 10px 0; color: var(--accent); font-size: .9rem; font-weight: 800; line-height: 1.55; }
    .context-rating { display: flex; flex-wrap: wrap; gap: .45rem; margin-top: .75rem; }
    .context-rate-btn { border: 1.5px solid var(--border); background: #fff; color: var(--muted); border-radius: 999px; padding: .42rem .65rem; font-family: sans-serif; font-size: .78rem; font-weight: 800; cursor: pointer; transition: all .15s; }
    .context-rate-btn:hover, .context-rate-btn.active { border-color: var(--accent); color: var(--accent); background: var(--tag-bg); }
    .context-item.unrated { border-color: #f59e0b; box-shadow: 0 0 0 3px rgba(245,158,11,.12); }
    .context-sync { margin-top: 1rem; padding: 1rem; border: 1.5px solid var(--border); border-radius: 14px; background: #f8fafc; font-family: sans-serif; }
    .context-progress { color: var(--muted); font-size: .86rem; font-weight: 800; margin-bottom: .65rem; }
    .context-sync-btn { width: 100%; border: none; border-radius: 12px; padding: .75rem 1rem; background: var(--accent); color: #fff; font-family: sans-serif; font-size: .9rem; font-weight: 800; cursor: pointer; }
    .context-sync-btn:disabled { background: var(--muted); cursor: default; }
    .context-result { display: none; margin-top: .75rem; padding: .75rem .9rem; border-radius: 10px; font-size: .86rem; line-height: 1.6; }
    .context-result.success { display: block; background: #f0fdf4; color: #166534; border: 1.5px solid #bbf7d0; }
    .context-result.warn { display: block; background: #fffbeb; color: #92400e; border: 1.5px solid #fde68a; }

    /* Daily Feedback */
    .feedback-form { display: flex; flex-direction: column; gap: 1rem; font-family: sans-serif; }
    .feedback-help { color: var(--muted); font-size: .86rem; line-height: 1.6; }
    .feedback-group { display: flex; flex-direction: column; gap: .55rem; }
    .feedback-label { color: var(--text); font-size: .86rem; font-weight: 800; }
    .feedback-choice-row, .feedback-check-row { display: flex; flex-wrap: wrap; gap: .5rem; }
    .feedback-choice { border: 1.5px solid var(--border); background: #fff; color: var(--text); border-radius: 99px; padding: .5rem .8rem; font-family: sans-serif; font-weight: 800; cursor: pointer; }
    .feedback-choice.active { border-color: var(--accent); background: var(--tag-bg); color: var(--accent); }
    .feedback-check { display: inline-flex; align-items: center; gap: .35rem; border: 1.5px solid var(--border); border-radius: 99px; padding: .45rem .65rem; color: var(--muted); font-size: .82rem; cursor: pointer; }
    .feedback-check input { accent-color: var(--accent); }
    .feedback-input, .feedback-note { width: 100%; border: 1.5px solid var(--border); border-radius: 12px; padding: .75rem .85rem; font-family: sans-serif; font-size: .9rem; color: var(--text); background: #fff; }
    .feedback-note { min-height: 86px; resize: vertical; }
    .feedback-actions { display: flex; flex-wrap: wrap; gap: .6rem; align-items: center; }
    .feedback-save, .feedback-clear { align-self: flex-start; border-radius: 12px; padding: .75rem 1rem; font-family: sans-serif; font-weight: 800; cursor: pointer; }
    .feedback-save { border: none; background: var(--accent); color: #fff; }
    .feedback-clear { border: 1.5px solid var(--border); background: #fff; color: var(--muted); }
    .feedback-status { min-height: 1.2rem; color: var(--muted); font-size: .82rem; line-height: 1.5; }
    .feedback-status.saved { color: #166534; }
    .feedback-status.warn { color: #991b1b; }
    .ability-focus { display: grid; gap: .75rem; font-family: sans-serif; }
    .ability-focus-row { display: flex; flex-wrap: wrap; gap: .5rem; }
    .ability-pill { display: inline-flex; align-items: center; gap: .35rem; border-radius: 99px; padding: .42rem .68rem; background: var(--tag-bg); color: var(--accent); font-size: .8rem; font-weight: 800; }
    .ability-pill.secondary { background: #f0fdf4; color: #166534; }
    .ability-evidence { border-left: 4px solid var(--accent); border-radius: 0 12px 12px 0; background: #f8fafc; padding: .85rem 1rem; color: var(--muted); font-size: .86rem; line-height: 1.65; }

    /* Mission */
    .mission-box { display: grid; gap: .65rem; padding: 1rem 1.1rem; border-left: 4px solid var(--accent2); border-radius: 0 12px 12px 0; background: var(--highlight); font-family: sans-serif; }
    .mission-title { font-size: 1.05rem; font-weight: 800; color: #78350f; line-height: 1.45; }
    .mission-goal, .mission-success, .mission-input { color: #92400e; font-size: .9rem; line-height: 1.6; }

    /* Role-play */
    .roleplay-subtitle { font-family: sans-serif; font-size: .88rem; color: var(--muted); margin-bottom: 1rem; line-height: 1.6; }
    .roleplay-list { display: grid; gap: .65rem; font-family: sans-serif; }
    .roleplay-turn { display: grid; grid-template-columns: 6.5rem 1fr; gap: .7rem; align-items: start; padding: .75rem .85rem; border: 1.5px solid var(--border); border-radius: 12px; background: #fff; }
    .roleplay-speaker { color: var(--accent); font-size: .78rem; font-weight: 800; }
    .roleplay-line { color: var(--text); font-size: .92rem; line-height: 1.55; }
    .roleplay-branch { margin-top: .25rem; padding: .55rem .7rem; border-radius: 8px; background: #f8fafc; color: var(--muted); font-size: .82rem; line-height: 1.5; }

    @media (max-width: 500px) {
      .card { padding: 1.4rem 1.2rem; }
      .player-card { padding: 1.3rem 1.2rem; }
      .header h1 { font-size: 1.3rem; }
      .rq-opts { grid-template-columns: 1fr; }
    }
  </style>
</head>
<body>
<div class="container">

  <div class="header">
    <div class="date-badge">[英文月份 日, 年] · Day [累計天數]</div>
    <h1>[文章標題，關鍵詞用 <span> 包住]</h1>
    <p class="subtitle">A2 → B1 · Daily English Reading</p>
  </div>

  <div class="player-card">
    <div class="player-label">🎧 2-Minute Listening Practice</div>
    <div class="player-title">[文章標題]</div>
    <audio id="article-audio" controls>
      <source src="article.mp3" type="audio/mpeg" />
    </audio>
    <div class="player-controls">
      <button class="loop-btn" type="button" onclick="toggleLoop(this)">🔁 循環播放</button>
      <div class="speed-control">
        <span class="speed-label">播放速度</span>
        <div class="speed-group" role="group" aria-label="播放速度">
          <button class="speed-btn" type="button" data-rate="0.75" aria-pressed="false" onclick="setPlaybackSpeed(0.75)">0.75×</button>
          <button class="speed-btn active" type="button" data-rate="1" aria-pressed="true" onclick="setPlaybackSpeed(1)">1×</button>
          <button class="speed-btn" type="button" data-rate="1.25" aria-pressed="false" onclick="setPlaybackSpeed(1.25)">1.25×</button>
        </div>
      </div>
    </div>
  </div>

  <div id="word-popup">
    <button class="pop-close" onclick="closePopup()">✕</button>
    <div id="pop-content"></div>
  </div>

  <div class="card">
    <div class="card-title">🎯 Mission</div>
    <div class="mission-box">
      <div class="mission-title">[MISSION_TITLE]</div>
      <div class="mission-goal">[MISSION_GOAL]</div>
      <div class="mission-success"><strong>成功條件：</strong>[MISSION_SUCCESS_CRITERIA]</div>
      <div class="mission-input"><strong>英文輸入：</strong>[MISSION_INPUT_TYPE]</div>
    </div>
  </div>

  <div class="card">
    <div class="card-title">🗺️ Ability Focus</div>
    <div class="ability-focus">
      <div class="ability-focus-row">
        <!-- primary abilities use ability-pill; secondary abilities add secondary class -->
        [ABILITY_PILLS_HTML]
      </div>
      <div class="ability-evidence">今天的能力證據：[ABILITY_EVIDENCE_TEXT]</div>
    </div>
  </div>

  <div class="card">
    <div class="card-title">📖 Today's Article</div>
    <div class="legend">
      <div class="legend-item"><div class="legend-dot vocab"></div>今日單字</div>
      <div class="legend-item"><div class="legend-dot review"></div>複習單字</div>
      <div class="legend-item"><div class="legend-dot phrase"></div>重要片語</div>
      <div class="legend-item" style="color:var(--accent);font-size:.8rem;">🔊 點擊播放單句</div>
      <div class="legend-item sentence-mode">
        <span class="sentence-mode-label">單句模式</span>
        <span class="sentence-mode-group" role="group" aria-label="單句播放模式">
          <button type="button" class="sentence-mode-btn active" data-mode="once" onclick="setSentenceMode('once', this)">單次</button>
          <button type="button" class="sentence-mode-btn" data-mode="loop" onclick="setSentenceMode('loop', this)">循環</button>
        </span>
      </div>
    </div>
    <div class="article-body" id="article-body">
      <!--
        每個句子用 <span class="sent" data-idx="N" data-speaker="narrator|traveler|staff" data-text="純文字句子（不含 HTML 或角色前綴）"> 包住。
        句子內的單字和片語仍用 vocab-word / phrase-chunk span。
        每句開頭放一個播放按鈕：<button class="sent-btn" onclick="playSent(this)" title="播放這句">🔊</button>

        範例格式（兩段、三句）：
        <p>
          <span class="sent" data-idx="1" data-text="I went to the market."><button class="sent-btn" onclick="playSent(this)" title="播放這句">🔊</button>I went to the <span class="vocab-word" data-word="market">market</span>.</span>
          <span class="sent" data-idx="2" data-text="It was very busy and I felt exhausted."><button class="sent-btn" onclick="playSent(this)" title="播放這句">🔊</button>It was very busy and I felt <span class="review-word" data-word="exhausted">exhausted</span>.</span>
        </p>
        <p>
          <span class="sent" data-idx="3" data-text="I picked up some fresh vegetables."><button class="sent-btn" onclick="playSent(this)" title="播放這句">🔊</button>I <span class="phrase-chunk" data-phrase="picked up">picked up</span> some fresh vegetables.</span>
        </p>

        標記規則：
        - 今日新單字：vocab-word（橘色）
        - 融入文章的複習單字：review-word（紫色）
        - 重要片語：phrase-chunk（綠色）
        - data-idx 從 1 開始連續編號（跨段落不重設）
        - data-text 必須是純文字，不含任何 HTML tag
        - 對話正文不顯示 Staff: / Me:；用 data-speaker 提供各角色聲線生成所需資訊（角色見 assets/voices.json）
      -->
      [文章段落 HTML]
    </div>
  </div>

  <div class="card">
    <div class="card-title">📚 New Words Today</div>
    <table class="vocab-table">
      <thead><tr><th>Word</th><th>詞性</th><th>中文 / Example</th></tr></thead>
      <tbody>
        <!-- 每個單字一行：
        <tr>
          <td><strong>word</strong></td>
          <td><span class="pos-badge">n.</span></td>
          <td><div class="zh-meaning">中文意思</div><div class="example-sent">Example sentence.</div></td>
        </tr>
        -->
        [單字表 HTML]
      </tbody>
    </table>
  </div>

  <div class="card">
    <div class="card-title">🔗 Key Phrases</div>
    <div class="phrase-list">
      <!-- 每個片語：
      <div class="phrase-item">
        <div class="ph-text">go through</div>
        <div class="ph-zh">通過、經歷（某個過程）</div>
        <div class="ph-note">文章用法：go through security → 通過安檢</div>
      </div>
      -->
      [片語列表 HTML]
    </div>
  </div>

  <div class="card">
    <div class="card-title">✏️ Quiz</div>
    <!-- 3 題測驗，正確答案的 quiz-option 用 onclick="answer(this,'correct')"，錯誤用 onclick="answer(this,'wrong')" -->
    [測驗 HTML]
    <button class="answers-btn" onclick="toggleAnswers()">顯示答案</button>
    <div class="answers-reveal" id="answers-reveal">
      ✅ &nbsp;Q1: <strong>[答案]</strong> &nbsp;｜&nbsp; Q2: <strong>[答案]</strong> &nbsp;｜&nbsp; Q3: <strong>[答案]</strong>
    </div>
  </div>

  <div class="card">
    <div class="card-title">🧠 Active Recall Quiz</div>
    <p class="rq-subtitle">看中文意思，選出正確的英文單字</p>
    <!--
      填寫說明：
      若有到期複習單字，為每個出一題（格式如下）：
      <div class="rq-item" data-word="[英文單字原文]" data-correct="[正確答案值，與某個選項的 data-val 完全一致]">
        <div class="rq-zh">[中文意思] <span class="rq-pos">[詞性]</span></div>
        <div class="rq-opts">
          <button class="rq-opt" data-val="[選項A]" onclick="rqSelect(this)">[選項A]</button>
          <button class="rq-opt" data-val="[選項B]" onclick="rqSelect(this)">[選項B]</button>
          <button class="rq-opt" data-val="[選項C]" onclick="rqSelect(this)">[選項C]</button>
          <button class="rq-opt" data-val="[選項D]" onclick="rqSelect(this)">[選項D]</button>
        </div>
      </div>
      注意：4 個選項中 1 個正確 + 3 個干擾，隨機順序排列，正確答案不可固定在同一位置。
      若今天無到期複習單字：
      <div class="review-msg">今天沒有需要複習的單字！繼續保持 💪</div>
    -->
    [REVIEW_QUIZ_HTML]
    <div id="rq-result" style="display:none"></div>
    <button id="rq-submit-btn" onclick="submitReviewQuiz()">提交答案 &amp; 同步 SRS 記錄</button>
  </div>

  <div class="card">
    <div class="card-title">🌉 Speaking Bridge</div>
    <p class="bridge-subtitle">用 2–7 天前學的單字練習開口<br>短期記憶已淡，這才是真正的記憶測試 💪</p>
    <!--
      橋接訓練說明：
      從 learning.json 取 dateAdded 在 2–7 天前的單字（最多 4 個）。
      每個單字出 3 層練習，全部用 bridgeReveal(btn) 翻牌顯示答案。

      有單字時，每個單字格式如下：
      <div class="bridge-item">
        <div class="bridge-word-header">
          <span class="bridge-word-zh">日常慣例</span>
          <span class="pos-badge">n.</span>
          <span class="bridge-day-badge">3 天前</span>
        </div>
        <div class="bridge-level">
          <div class="bridge-level-label">Lv.1 重組＋填空</div>
          <div class="bridge-zh-prompt">「[該句的中文翻譯]」</div>
          <div class="bridge-scramble">keep / morning / to / I / a / try / <span class="bridge-blank">____</span> / healthy</div>
          <button class="bridge-reveal-btn" onclick="bridgeReveal(this)">顯示答案</button>
          <div class="bridge-answer" style="display:none">I try to keep a healthy morning routine.</div>
        </div>
        <div class="bridge-level">
          <div class="bridge-level-label">Lv.2 中翻英（新情境）</div>
          <div class="bridge-zh-prompt">「你有固定的睡前習慣嗎？」先試著說出英文，再點顯示。</div>
          <button class="bridge-reveal-btn" onclick="bridgeReveal(this)">顯示參考答案</button>
          <div class="bridge-answer" style="display:none">Do you have a bedtime routine?</div>
        </div>
      </div>

      學習天數不足時（2–7天前無單字）：
      <div class="bridge-none">學習天數尚不足 2 天，明天開始會出現橋接練習！加油 💪</div>
    -->
    [BRIDGE_HTML]
  </div>

  <div class="card">
    <div class="card-title">🎭 Role-play</div>
    <p class="roleplay-subtitle">先遮住參考答案，依序說出你的回應。第三或第四回合必須處理資訊改變、聽不懂、澄清或替代方案。</p>
    <div class="roleplay-list">
      [ROLEPLAY_HTML]
    </div>
  </div>

  <div class="card">
    <div class="card-title">🎯 Context Recall</div>
    <p class="context-subtitle">看中文情境，先自己說出英文，再點開參考答案。最後自評提取狀態，全部評完後可同步到句子 SRS。</p>
    <div class="context-list">
      <!--
        每篇至少 8 題，建議 8–10 題。
        題目格式：
        <div class="context-item" data-sentence-id="YYYY-MM-DD-short-kebab-answer">
          <div class="context-top">
            <div class="context-prompt">我現在該離開嗎？</div>
            <span class="context-level">Lv.1 有提示</span>
          </div>
          <div class="context-hint">提示：Should I ... now?</div>
          <button class="bridge-reveal-btn" onclick="bridgeReveal(this)">顯示參考答案</button>
          <div class="context-answer" style="display:none">Should I leave now?</div>
          <div class="context-rating">
            <button class="context-rate-btn" data-rating="remembered" onclick="rateContextRecall(this)" type="button">想起來</button>
            <button class="context-rate-btn" data-rating="hinted" onclick="rateContextRecall(this)" type="button">有提示才想起來</button>
            <button class="context-rate-btn" data-rating="forgot" onclick="rateContextRecall(this)" type="button">想不起來</button>
          </div>
        </div>

        Level 使用：
        - Lv.1 有提示：中文情境 + 少量英文句型提示
        - Lv.2 無提示：只給中文情境
        - Lv.3 自由應答：允許多種答案，參考答案可用 / 分隔
        - data-sentence-id 必須與 vocabulary/sentences.json 的 id 相同
      -->
      [CONTEXT_RECALL_HTML]
    </div>
    <div class="context-sync">
      <div class="context-progress" id="context-progress">已評分 0 / [CONTEXT_RECALL_COUNT] 題</div>
      <button class="context-sync-btn" id="context-sync-btn" onclick="syncContextRecall()" type="button">同步句子 SRS</button>
      <div class="context-result" id="context-result" aria-live="polite"></div>
    </div>
  </div>

  <div class="card">
    <div class="card-title">💡 Learning Tips</div>
    <div class="tips-box">[今日學習建議，繁體中文]</div>
  </div>

  <div class="card">
    <div class="card-title">🧭 Daily Feedback</div>
    <div class="feedback-form" data-feedback-form data-feedback-date="[日期]">
      <p class="feedback-help">用 30 秒留下今天的難度與卡點。這會先存在這台瀏覽器，之後可用來調整每日訓練。</p>
      <div class="feedback-group">
        <div class="feedback-label">今天難度</div>
        <div class="feedback-choice-row">
          <button class="feedback-choice" data-feedback-difficulty="too-easy" type="button">太簡單</button>
          <button class="feedback-choice" data-feedback-difficulty="just-right" type="button">剛好</button>
          <button class="feedback-choice" data-feedback-difficulty="too-hard" type="button">太難</button>
        </div>
      </div>
      <div class="feedback-group">
        <div class="feedback-label">今日卡點</div>
        <div class="feedback-check-row">
          <label class="feedback-check"><input name="feedback-friction" type="checkbox" value="vocabulary">單字</label>
          <label class="feedback-check"><input name="feedback-friction" type="checkbox" value="listening">聽力</label>
          <label class="feedback-check"><input name="feedback-friction" type="checkbox" value="speaking">口說</label>
          <label class="feedback-check"><input name="feedback-friction" type="checkbox" value="reading">文章理解</label>
          <label class="feedback-check"><input name="feedback-friction" type="checkbox" value="sentence">句型</label>
        </div>
      </div>
      <div class="feedback-group">
        <label class="feedback-label" for="feedback-useful">今日最有用一句</label>
        <input class="feedback-input" id="feedback-useful" name="feedback-useful" type="text" value="[今日 survival sentence]">
      </div>
      <div class="feedback-group">
        <label class="feedback-label" for="feedback-note">補充卡點</label>
        <textarea class="feedback-note" id="feedback-note" name="feedback-note" placeholder="例如：文章可以，但聽力第 10 句跟不上。"></textarea>
      </div>
      <div class="feedback-actions">
        <button class="feedback-save" data-feedback-save type="button">儲存今日回饋</button>
        <button class="feedback-clear" data-feedback-clear type="button">清除今日回饋</button>
      </div>
      <div class="feedback-status" data-feedback-status aria-live="polite"></div>
    </div>
  </div>

  <div class="card">
    <div class="card-title">🔁 Review Words</div>
    <!--
    有到期複習單字時，每個單字顯示一行，加上狀態標籤：
    <table class="vocab-table">
      <thead><tr><th>Word</th><th>詞性</th><th>中文 / Example</th><th>狀態</th></tr></thead>
      <tbody>
        <tr>
          <td><strong>example</strong></td>
          <td><span class="pos-badge">n.</span></td>
          <td><div class="zh-meaning">例子</div><div class="example-sent">This is an example.</div></td>
          <td><span class="review-tag today">今天複習 🔔</span></td>
        </tr>
        <tr>
          <td><strong>airport</strong></td>
          <td><span class="pos-badge">n.</span></td>
          <td><div class="zh-meaning">機場</div><div class="example-sent">We arrived at the airport early.</div></td>
          <td><span class="review-tag overdue">逾期 2 天 ⚠️</span></td>
        </tr>
      </tbody>
    </table>

    無到期單字但有未來複習時：
    <div class="review-msg">今天沒有到期的複習 ✅ 下一個複習：<strong>stressful</strong>（還有 2 天）</div>

    完全沒有任何單字（第一天）：
    <div class="review-msg">今天是第一天，明天開始會有複習單字！加油 💪</div>
    -->
    [複習單字 HTML]
  </div>

</div>
<script src="../../assets/srs.js"></script>
<script src="../../assets/sentence-srs.js"></script>
<script src="../../assets/feedback.js"></script>
<script>
  function getAssetBasePath() {
    const path = window.location.pathname;
    if (path.endsWith('/')) return path;
    if (/\.[^/]+$/.test(path)) return path.replace(/[^/]+$/, '');
    return path + '/';
  }

  function buildAssetUrl(filename) {
    return getAssetBasePath() + filename;
  }

  // Sentence-by-sentence playback
  const sentAudio = new Audio();
  let activeSentBtn = null;
  let sentencePlaybackMode = 'once';
  let playbackSpeed = 1;

  function resetSentBtn(btn) {
    if (!btn) return;
    btn.classList.remove('playing');
    btn.textContent = '🔊';
  }

  function stopSentencePlayback() {
    sentAudio.pause();
    sentAudio.currentTime = 0;
    sentAudio.loop = false;
    resetSentBtn(activeSentBtn);
    activeSentBtn = null;
  }

  function syncPlaybackSpeedButtons() {
    document.querySelectorAll('.speed-btn').forEach(btn => {
      const active = Math.abs(Number(btn.dataset.rate) - playbackSpeed) < 0.001;
      btn.classList.toggle('active', active);
      btn.setAttribute('aria-pressed', String(active));
    });
  }

  function setPlaybackSpeed(rate) {
    playbackSpeed = Number(rate);
    const articleAudio = document.getElementById('article-audio');
    articleAudio.playbackRate = playbackSpeed;
    sentAudio.playbackRate = playbackSpeed;
    syncPlaybackSpeedButtons();
  }

  function syncSentenceModeButtons() {
    document.querySelectorAll('.sentence-mode-btn').forEach(btn => {
      btn.classList.toggle('active', btn.dataset.mode === sentencePlaybackMode);
    });
  }

  function setSentenceMode(mode) {
    sentencePlaybackMode = mode;
    syncSentenceModeButtons();
    if (activeSentBtn && !sentAudio.paused) {
      sentAudio.loop = sentencePlaybackMode === 'loop';
    }
  }

  function playSent(btn) {
    const idx = btn.closest('.sent').dataset.idx;
    const src = buildAssetUrl(`s${String(idx).padStart(2,'0')}.mp3`);
    if (activeSentBtn === btn && !sentAudio.paused) {
      stopSentencePlayback();
      return;
    }
    stopSentencePlayback();
    sentAudio.src = src;
    sentAudio.loop = sentencePlaybackMode === 'loop';
    sentAudio.playbackRate = playbackSpeed;
    activeSentBtn = btn; btn.classList.add('playing'); btn.textContent = '⏸';
    sentAudio.onended = () => {
      if (sentAudio.loop) return;
      resetSentBtn(btn);
      activeSentBtn = null;
    };
    sentAudio.onerror = () => {
      stopSentencePlayback();
    };
    sentAudio.play();
  }

  // Quiz
  function answer(el, type) {
    const group = el.closest('.quiz-options');
    if (group.querySelector('.correct, .wrong')) return;
    el.classList.add(type);
  }
  function toggleAnswers() {
    const el = document.getElementById('answers-reveal');
    const btn = document.querySelector('.answers-btn');
    if (el.style.display === 'block') { el.style.display='none'; btn.textContent='顯示答案'; }
    else { el.style.display='block'; btn.textContent='隱藏答案'; }
  }

  // Active Recall Quiz
  function rqSelect(btn) {
    const opts = btn.closest('.rq-opts').querySelectorAll('.rq-opt');
    opts.forEach(b => b.classList.remove('selected'));
    btn.classList.add('selected');
  }

  async function submitReviewQuiz() {
    const items = document.querySelectorAll('.rq-item');
    if (!items.length) return;

    // Collect answers
    const results = [];
    let allAnswered = true;
    items.forEach(item => {
      const sel = item.querySelector('.rq-opt.selected');
      if (!sel) { allAnswered = false; return; }
      results.push({ word: item.dataset.word, correct: sel.dataset.val === item.dataset.correct });
    });
    if (!allAnswered) { alert('請先回答所有題目！'); return; }

    // Show correct/wrong on each question
    items.forEach(item => {
      const correct = item.dataset.correct;
      item.querySelectorAll('.rq-opt').forEach(b => {
        b.setAttribute('disabled', '');
        if (b.dataset.val === correct) b.classList.add('correct');
        else if (b.classList.contains('selected')) b.classList.add('wrong');
        b.classList.remove('selected');
      });
    });

    const today = window.SrsReview.localYmd();
    const score = results.filter(r => r.correct).length;
    const submitBtn = document.getElementById('rq-submit-btn');
    const resultEl = document.getElementById('rq-result');

    // Extra practice protection: already submitted today
    if (window.SrsReview.isAlreadySynced('rq_done_', today)) {
      resultEl.innerHTML = '✅ 今天已完成複習（額外練習）：' + score + '/' + results.length + ' 題答對，SRS 未更新';
      resultEl.className = 'success';
      resultEl.style.display = 'block';
      submitBtn.textContent = '已完成'; submitBtn.disabled = true;
      return;
    }

    submitBtn.disabled = true; submitBtn.textContent = '同步中...';

    try {
      await window.SrsReview.syncReviewResults(results, {
        today,
        storagePrefix: 'rq_done_',
        commitPrefix: 'SRS update: review quiz'
      });
      resultEl.innerHTML = '🎉 複習完成！' + score + '/' + results.length + ' 題答對，SRS 記錄已更新 ✅';
      resultEl.className = (score === results.length) ? 'success' : 'partial';
      resultEl.style.display = 'block';
      submitBtn.textContent = '✅ 已同步';

    } catch (err) {
      submitBtn.disabled = false;
      submitBtn.textContent = '提交答案 & 同步 SRS 記錄';
      alert('同步失敗：' + err.message);
    }
  }

  // Hide submit button if no review quiz items
  document.addEventListener('DOMContentLoaded', () => {
    const articleAudio = document.getElementById('article-audio');
    const articleSrc = buildAssetUrl('article.mp3');
    articleAudio.src = articleSrc;
    articleAudio.preload = 'metadata';
    articleAudio.load();
    articleAudio.addEventListener('ratechange', () => {
      playbackSpeed = articleAudio.playbackRate;
      sentAudio.playbackRate = playbackSpeed;
      syncPlaybackSpeedButtons();
    });
    setPlaybackSpeed(1);

    syncSentenceModeButtons();
    updateContextProgress();
    if (window.LearningFeedback) window.LearningFeedback.initDailyFeedback();
    if (!document.querySelector('.rq-item')) {
      const btn = document.getElementById('rq-submit-btn');
      if (btn) btn.style.display = 'none';
    }
  });

  // Loop playback toggle
  function toggleLoop(btn) {
    const audio = document.getElementById('article-audio');
    audio.loop = !audio.loop;
    btn.classList.toggle('active', audio.loop);
  }

  // Speaking Bridge reveal toggle
  function bridgeReveal(btn) {
    const ans = btn.nextElementSibling;
    if (ans.style.display === 'block') {
      ans.style.display = 'none';
      btn.textContent = btn.textContent.replace('隱藏', '顯示');
    } else {
      ans.style.display = 'block';
      btn.textContent = btn.textContent.replace('顯示', '隱藏');
    }
  }

  function getContextRecallItems() {
    return Array.from(document.querySelectorAll('.context-item[data-sentence-id]'));
  }

  function getContextRecallResults() {
    return getContextRecallItems().map(item => ({
      id: item.dataset.sentenceId,
      rating: item.dataset.rating || ''
    }));
  }

  function updateContextProgress() {
    const results = getContextRecallResults();
    const rated = results.filter(result => result.rating).length;
    const progressEl = document.getElementById('context-progress');
    if (progressEl) progressEl.textContent = `已評分 ${rated} / ${results.length} 題`;
  }

  function rateContextRecall(btn) {
    const item = btn.closest('.context-item[data-sentence-id]');
    if (!item) return;
    item.dataset.rating = btn.dataset.rating;
    item.classList.remove('unrated');
    item.querySelectorAll('.context-rate-btn').forEach(rateBtn => {
      rateBtn.classList.toggle('active', rateBtn === btn);
    });
    updateContextProgress();
  }

  async function syncContextRecall() {
    if (!window.SentenceSrs) {
      alert('句子 SRS 模組尚未載入，請重新整理後再試。');
      return;
    }

    const items = getContextRecallItems();
    const missing = items.filter(item => !item.dataset.rating);
    if (missing.length) {
      items.forEach(item => item.classList.remove('unrated'));
      missing.forEach(item => item.classList.add('unrated'));
      missing[0].scrollIntoView({ behavior: 'smooth', block: 'center' });
      alert(`還有 ${missing.length} 題尚未自評，已幫你跳到第一題。`);
      return;
    }

    const today = window.SentenceSrs.localYmd();
    const resultEl = document.getElementById('context-result');
    const syncBtn = document.getElementById('context-sync-btn');
    const results = getContextRecallResults();

    if (window.SentenceSrs.isAlreadySynced('context_srs_done_', today)) {
      resultEl.textContent = '今天已同步過句子 SRS；這次當作額外練習，不重複更新。';
      resultEl.className = 'context-result success';
      syncBtn.disabled = true;
      syncBtn.textContent = '今天已同步';
      return;
    }

    syncBtn.disabled = true;
    syncBtn.textContent = '同步中...';

    try {
      const synced = await window.SentenceSrs.syncSentenceResults(results, {
        today,
        storagePrefix: 'context_srs_done_',
        commitPrefix: 'Sentence SRS update: context recall'
      });
      resultEl.textContent = `句子 SRS 已同步：更新 ${synced.updatedCount} 題，略過 ${synced.skippedCount} 題。`;
      resultEl.className = 'context-result success';
      syncBtn.textContent = '已同步句子 SRS';
    } catch (err) {
      resultEl.textContent = '同步失敗：' + err.message;
      resultEl.className = 'context-result warn';
      syncBtn.disabled = false;
      syncBtn.textContent = '同步句子 SRS';
    }
  }

  // Vocab, Review & Phrase data
  const VOCAB = {
    // '[word]': { pos:'n.', zh:'中文', example:'例句' },
    [VOCAB_DATA]
  };
  const REVIEW = {
    // '[word]': { pos:'n.', zh:'中文', example:'例句' },
    [REVIEW_DATA]
  };
  const PHRASES = {
    // '[phrase]': { zh:'中文', note:'文章用法說明', type:'Phrasal Verb' },
    [PHRASE_DATA]
  };

  // Popup
  const popup = document.getElementById('word-popup');
  const popContent = document.getElementById('pop-content');
  const defCache = {};
  let _anchor = null;

  function showPopup(word, anchorEl, type) {
    _anchor = anchorEl;
    popContent.innerHTML = '';
    const key = word.toLowerCase();
    if (type === 'vocab' && VOCAB[key]) {
      const v = VOCAB[key];
      popContent.innerHTML = `<div class="pop-word">${word} <span class="pop-badge vocab">今日單字</span></div>
        <span class="pop-badge" style="margin:.2rem 0 .3rem;display:inline-block">${v.pos}</span>
        <div class="pop-example">"${v.example}"</div>
        <button class="pop-zh-btn" onclick="revealZh(this)">👁 看中文翻譯</button>
        <div class="pop-zh" style="display:none">${v.zh}</div>`;
    } else if (type === 'review' && REVIEW[key]) {
      const rv = REVIEW[key];
      popContent.innerHTML = `<div class="pop-word">${word} <span class="pop-badge review">複習單字</span></div>
        <span class="pop-badge" style="margin:.2rem 0 .3rem;display:inline-block">${rv.pos}</span>
        <div class="pop-example">"${rv.example}"</div>
        <button class="pop-zh-btn" onclick="revealZh(this)">👁 看中文翻譯</button>
        <div class="pop-zh" style="display:none">${rv.zh}</div>`;
    } else if (type === 'phrase' && PHRASES[key]) {
      const ph = PHRASES[key];
      popContent.innerHTML = `<div class="pop-word">${word} <span class="pop-badge phrase">片語</span></div>
        <span class="pop-type-badge">${ph.type}</span>
        <div class="pop-note">${ph.note}</div>
        <button class="pop-zh-btn" onclick="revealZh(this)">👁 看中文</button>
        <div class="pop-zh" style="display:none">${ph.zh}</div>`;
    } else {
      popContent.innerHTML = `<div class="pop-word">${word}</div><div class="pop-loading">查詢中…</div>`;
      fetchDef(key).then(html => { popContent.innerHTML = html; positionPopup(anchorEl); });
    }
    popup.style.display = 'block';
    positionPopup(anchorEl);
  }

  function revealZh(btn) {
    btn.nextElementSibling.style.display = 'block';
    btn.style.display = 'none';
    if (_anchor) positionPopup(_anchor);
  }

  function positionPopup(el) {
    const r = el.getBoundingClientRect();
    const pw = popup.offsetWidth || 260, ph = popup.offsetHeight || 120;
    let left = r.left;
    let top = r.bottom + 8;
    if (left + pw > window.innerWidth - 12) left = window.innerWidth - pw - 12;
    if (left < 12) left = 12;
    if (r.bottom + ph + 8 > window.innerHeight) top = r.top - ph - 8;
    if (top < 8) top = 8;
    popup.style.left = left + 'px';
    popup.style.top = top + 'px';
  }

  function closePopup() { popup.style.display = 'none'; }

  async function fetchDef(word) {
    if (defCache[word]) return defCache[word];
    try {
      const res = await fetch(`https://api.dictionarapi.dev/api/v2/entries/en/${word}`);
      if (!res.ok) throw new Error();
      const data = await res.json();
      const entry = data[0];
      const meanings = entry.meanings.slice(0,2).map(m => {
        const def = m.definitions[0];
        const ex = def.example ? `<div class="pop-example">"${def.example}"</div>` : '';
        return `<div style="margin-top:.4rem"><span class="pop-badge">${m.partOfSpeech}</span><div class="pop-def">${def.definition}</div>${ex}</div>`;
      }).join('');
      const html = `<div class="pop-word">${entry.word}</div>${meanings}`;
      return defCache[word] = html;
    } catch {
      return defCache[word] = `<div class="pop-word">${word}</div><div class="pop-def" style="margin-top:.3rem">查無結果</div>`;
    }
  }

  document.addEventListener('DOMContentLoaded', () => {
    document.getElementById('article-body').addEventListener('click', e => {
      const v  = e.target.closest('.vocab-word');
      const rv = e.target.closest('.review-word');
      const ph = e.target.closest('.phrase-chunk');
      if (v)       showPopup(v.dataset.word,    v,  'vocab');
      else if (rv) showPopup(rv.dataset.word,   rv, 'review');
      else if (ph) showPopup(ph.dataset.phrase, ph, 'phrase');
    });
    document.addEventListener('click', e => {
      if (!popup.contains(e.target) && !e.target.closest('.vocab-word,.review-word,.phrase-chunk')) closePopup();
    });
  });
</script>
</body>
</html>
```

**填寫說明：**
- `[MISSION_TITLE]`：用一句簡短中文或英文寫出今天要完成的真實任務，例如「確認正確月台並問替代路線」。
- `[MISSION_GOAL]`：說明任務情境與學習者要做的事，不寫故事背景。
- `[MISSION_SUCCESS_CRITERIA]`：列出 2–3 個可驗收條件，例如「找出出發時間、確認月台、說出替代方案」。
- `[MISSION_INPUT_TYPE]`：標示主要英文輸入，例如「車站公告 + 短對話」、「搜尋結果 + 教學步驟」或「菜單 + 點餐對話」。
- `[VOCAB_DATA]`：填入今日新單字的 JS 物件，格式：`'word': { pos:'n.', zh:'中文', example:'例句' },`
  - `example` 必須示範該字的自然搭配或可重用短句框架；不要只顯示孤立字義。
- `[REVIEW_DATA]`：填入文章中融入的 2–3 個複習單字資料，從 learning.json 讀取對應欄位，格式同 VOCAB_DATA：`'word': { pos:'n.', zh:'中文', example:'例句' },`
- `[PHRASE_DATA]`：填入所有片語的 JS 物件，格式：`'go through': { zh:'通過', note:'文章用法：go through security → 通過安檢', type:'Phrasal Verb' },`
  - `type` 只能是 `'Phrasal Verb'`、`'Collocation'`、`'Fixed Expression'` 三者之一
  - 今日 2–3 個目標語塊的 `note` 要說明文章用法與可套用情境；若有經確認的直譯陷阱，可在其中 1 個補短對比。
- 文章中的 `vocab-word` span 的 `data-word` 要與 VOCAB 的 key 完全一致（小寫）
- 文章中的 `review-word` span 的 `data-word` 要與 REVIEW 的 key 完全一致（小寫）
- 文章中的 `phrase-chunk` span 的 `data-phrase` 要與 PHRASES 的 key 完全一致
- `[ROLEPLAY_HTML]`：填入至少 4 個回合的 Role-play，每回合使用 `<div class="roleplay-turn"><div class="roleplay-speaker">店員 / 你</div><div class="roleplay-line">英文句子</div></div>`；第三或第四回合必須加入資訊改變、聽不懂、澄清或替代方案分支，並讓「你」至少有 2 次需要自己產出英文。「你」的回合合計必須自然使用今天的 2–3 個目標語塊，不可只讓店員說出。
- `[REVIEW_QUIZ_HTML]`：針對 3e 找到的所有到期複習單字（排除 reviewCount >= 7），每個出一題。每題 4 個選項（1 正確 + 3 干擾），隨機排序。格式：
  ```html
  <div class="rq-item" data-word="exhausted" data-correct="exhausted">
    <div class="rq-zh">筋疲力盡的 <span class="rq-pos">adj.</span></div>
    <div class="rq-hint">I was ____ after the long flight.</div>
    <div class="rq-opts">
      <button class="rq-opt" data-val="routine" onclick="rqSelect(this)">routine</button>
      <button class="rq-opt" data-val="exhausted" onclick="rqSelect(this)">exhausted</button>
      <button class="rq-opt" data-val="elevator" onclick="rqSelect(this)">elevator</button>
      <button class="rq-opt" data-val="budget" onclick="rqSelect(this)">budget</button>
    </div>
  </div>
  ```
  `.rq-hint` 是從 learning.json 的 `exampleSentence` 取得，將目標單字替換成 `____`（複數形如 errands → ____s 時連 s 也要保留在 ____ 後）。
  若無到期複習單字，填入：`<div class="review-msg">今天沒有需要複習的單字！繼續保持 💪</div>`

---

### Step 5：產生語音檔

用 edge-tts 產生 MP3。需要產生兩種檔案：
1. `article.mp3`：整篇文章多聲線完整朗讀；自 2026-09-11 起必須落在 1 分 45 秒到 2 分 30 秒（105–150 秒）
2. `s01.mp3`, `s02.mp3`, ...：每個句子依 speaker 使用對應聲音個別朗讀（對應 Step 4 中 data-idx 的編號）

時長必須由實際生成的檔案驗收，不可只用字數推估。保留 `RATE = "-10%"`；若不足 1 分 45 秒，優先補足同一任務中的資訊確認、repair 與替代方案內容。若超過 2 分 30 秒，先刪除重複或低回報句子，不刪任務成功所需資訊、也不刪社交潤滑句。

**SENTENCES 陣列**：將文章每個句子依序列出純文字（順序必須與 HTML 中 data-idx 完全一致）：

```python
import asyncio, json, subprocess, edge_tts
from pathlib import Path

FOLDER = "./daily/[TODAY 替換成今天日期]"
RATE = "-10%"
# 聲線一律從 assets/voices.json 讀取，不可在此寫死。
VOICES = {
    role: cfg["voice"]
    for role, cfg in json.loads(
        Path("assets/voices.json").read_text(encoding="utf-8")
    )["roles"].items()
}

SENTENCES = [
    # speaker 只能是 assets/voices.json 的 roles：narrator / traveler / staff / companion
    {"text": "[S1 純文字，不含 Staff: / Me:]", "speaker": "narrator"},
    {"text": "[S2 純文字，不含 Staff: / Me:]", "speaker": "traveler"},
    {"text": "[S3 純文字]", "speaker": "staff"},
    # ... 所有句子
]

async def gen(text, speaker, path):
    c = edge_tts.Communicate(text, voice=VOICES[speaker], rate=RATE)
    await c.save(path)

async def main():
    paths = []
    for i, item in enumerate(SENTENCES, 1):
        path = f"{FOLDER}/s{i:02d}.mp3"
        await gen(item["text"], item["speaker"], path)
        paths.append(path)

    # 將已套用各角色聲線的逐句音檔依序合成完整文章。
    command = ["ffmpeg", "-y"]
    for path in paths:
        command.extend(["-i", path])
    inputs = "".join(f"[{i}:a]" for i in range(len(paths)))
    command.extend([
        "-filter_complex", f"{inputs}concat=n={len(paths)}:v=0:a=1[outa]",
        "-map", "[outa]", "-ar", "24000", "-ac", "1", "-b:a", "48k",
        f"{FOLDER}/article.mp3",
    ])
    subprocess.run(command, check=True)

asyncio.run(main())
```

**句間停頓（2026-09-10 現行做法，尚未定案）**

自 Day 110 起，合成 `article.mp3` 時會在句與句之間插入靜音：同一聲線約 **0.05 秒**、換人約 **0.12 秒**、階段切換約 **0.25 秒**；逐句 `sNN.mp3` 不加任何額外停頓。做法是用 `ffmpeg -f lavfi -i anullsrc` 產生對應長度的靜音檔，插進 concat 的輸入序列。

⚠️ 這組參數是試行值，尚未經使用者確認定案。**在使用者拍板前，後續 session 請沿用相同數值，不要自行調整**，以免每天的聽感不一致。對話比例提高後換人次數會明顯增加，這也是主音檔變長的原因之一。

將上方程式碼寫入 `/tmp/tts_today.py`，然後執行：
```bash
python3 /tmp/tts_today.py
```

#### Step 5a：句內停頓驗收（2026-12-03 起）

自 2026-12-03 的正式教材開始，每次合成後都要檢查句內停頓。適用於實際使用的語音來源（edge 或 Kokoro）。逐句音檔是 Article 的主要檢查入口，另有短段落盲聽時也要檢查。

1. **篩出要複核的音檔。** 用 FFmpeg `silencedetect` 掃描全部 `sNN.mp3`，以及當天有提供的 `listening.mp3`。以低於 `-38 dB` 且持續至少 `0.30 秒` 作為初篩，記下檔名與起訖時間。逐句檔的起頭和句尾留白可排除。盲聽段落要依逐字稿辨認句與句、說話者之間的停頓。試聽時發現的明顯短停頓也要列入複核。
2. **按停頓位置判定。** 用正常速度試聽，或用可核對的單字／音素時間對齊判斷斷點。保留合理的分句、換人及換段停頓。若停頓切開同一個畫面提示、專名、時間、數字、片語或其他應連讀的資訊，就要修正。初篩門檻只用來定位候選，禁止按時長批次裁剪靜音。
3. **優先修句子，再重生成。** 保持同一語音來源、角色聲線與語速，先調整語序，讓關鍵資訊落在容易連讀的位置。例：`Look for the words ‘Ride ended’ under your bike number.` 把 `Ride ended` 拆開時，可改為 `Look under your bike number for ‘Ride ended’.`。保留原意、真實介面文字與學習目標。同步更新正文或逐字稿，以及受影響的題目、答案與資料。
4. **驗證最終交付檔。** 重生成受影響的逐句音檔，並以同一版句子音訊重建 `article.mp3`、更新生成流程使用的 manifest。盲聽有修改時重生成該段並核對逐字稿。重掃修正檔，複核原斷點及附近詞句，並確認完整朗讀同一位置的節奏、聲線與總時長。

單一音檔篩查指令（每個應檢音檔各跑一次，將路徑換成當天檔案）：

```bash
ffmpeg -hide_banner -nostats -i daily/2026-12-03/s01.mp3 \
  -af 'silencedetect=noise=-38dB:d=0.30' -f null -
```

發布前記錄掃描檔數、候選數、已修句號或段落位置，以及重掃和複核結果。若無法確認的斷點仍可能影響理解，先釐清或修正再發布。此項由教材產出流程執行，目前 `validate_daily.py` 不會判斷自然斷句。

---

### Step 6：更新資料檔案

更新 `./vocabulary/learning.json`：
- 把今日 **3 個**新單字加入 words 陣列
- 每個單字格式：
```json
{
  "word": "example",
  "partOfSpeech": "n.",
  "chineseMeaning": "例子",
  "exampleSentence": "This is an example.",
  "dateAdded": "YYYY-MM-DD",
  "reviewCount": 0,
  "nextReview": "YYYY-MM-DD",
  "lastReviewedDate": null
}
```

**`nextReview` 計算規則（Spaced Repetition 科學間隔）：**

| reviewCount | 下次複習間隔 | 說明 |
|-------------|------------|------|
| 0（初次加入） | 今天 + 1 天 | 新增時設定 |
| 1 | 今天 + 3 天 | |
| 2 | 今天 + 7 天 | |
| 3 | 今天 + 14 天 | |
| 4 | 今天 + 30 天 | |
| 5 | 今天 + 60 天 | |
| 6 | 今天 + 90 天 | |
| ≥ 7 | 不再出現 | 已掌握，從複習佇列移除 |

⚠️ **SRS 更新規則（由瀏覽器 Active Recall Quiz 透過 GitHub API 負責，非排程任務）：**
- 答對：`reviewCount +1`，按上表計算新 `nextReview`，`lastReviewedDate = 今天`
- 答錯：`reviewCount = 0`，`nextReview = 明天`，`lastReviewedDate = 今天`
- 每天只有**第一次**作答才更新 SRS（`lastReviewedDate` 當天重複練習不會改變 SRS）

初次加入的單字：`reviewCount = 0`，`lastReviewedDate = null`，`nextReview = 明天（+1天）`。

更新 `./profile.json`：
- `totalDays` + 1
- `lastUpdated` = 今天日期
- `contentMode` 維持 `mission-based`
- `lastTopic` 固定為 `mission`
- `currentProgram` 維持 `Real-life English Missions`
- `currentModule` 更新為今天所屬模組，例如 `Transport & Getting Around`、`Hotels & Food`、`Problems & Repair`、`Travel Research & Instructions`
- 保留 `archivedSeries` 歷史欄位，不新增 `currentSeries` 或 `currentEpisode`

更新 `./ability_map.json`：
- 若檔案不存在，依下列結構建立；若已存在，保留既有 `abilities` 定義，只在 `sessions` 最前面新增今天紀錄。
- 每日 session 格式：
```json
{
  "date": "YYYY-MM-DD",
  "day": 72,
  "title": "Confirming the Right Platform",
  "url": "daily/YYYY-MM-DD/",
  "primary": ["travelSpeaking", "publicEnglish"],
  "secondary": ["onlineReading", "dailyResponse"],
  "evidence": ["Mission: confirm the right platform.", "Input: departure board.", "Can I take this train to the museum?"]
}
```
- 同一天若已存在 session，先更新該筆，不要重複新增。
- `primary` / `secondary` 只能使用 Step 3j 定義的四個能力 ID。

更新 `./vocabulary/sentences.json`：
- 若檔案不存在，依下列結構建立；若已存在，保留既有 `items`，只新增或更新今天 Context Recall 對應項目。
- 每個 Context Recall 題目都必須有一筆對應 item，且 `id` 必須與 HTML 的 `data-sentence-id` 完全一致。
- 同一個 `id` 若已存在，更新 `zhPrompt`、`answer`、`sourceDate`、`sourceTitle`、`abilities`、`level`、`hint`；保留既有 `reviewCount`、`nextReview`、`lastReviewedDate`、`lastRating`，避免重置學習進度。
- 新增 item 格式：
```json
{
  "id": "YYYY-MM-DD-short-kebab-answer",
  "type": "sentence",
  "zhPrompt": "我現在該離開嗎？",
  "answer": "Should I leave now?",
  "sourceDate": "YYYY-MM-DD",
  "sourceTitle": "Confirming the Right Platform",
  "abilities": ["travelSpeaking", "dailyResponse"],
  "level": "lv1",
  "hint": "Should I ... now?",
  "reviewCount": 0,
  "nextReview": "YYYY-MM-DD",
  "lastReviewedDate": null
}
```
- `nextReview` 初始值設為明天（+1 天）。
- `type` 可用 `sentence` 或 `context`；Lv.3 自由應答通常使用 `context`。

---

### Step 7：更新首頁清單、上傳 GitHub 並驗證上線

#### 7a. 在 `./index.html` 的 `<!-- DAYS_START -->` 與 `<!-- DAYS_END -->` 之間，**最前面**插入今天的項目：

```html
<a class="day-item" href="daily/[日期]/">
  <div class="day-left">
    <div class="day-date">[日期]</div>
    <div class="day-title">[文章標題]</div>
  </div>
  <div class="day-num">Day [累計天數]</div>
</a>
```

新項目要插在舊項目**上方**（最新的在最頂端）。

#### 7b. 產出後驗證：

先做人工內容驗收；下列項目目前不一定由 `validate_daily.py` 自動判定：
- 已完成「文章合理性與通順審查」，逐項確認因果解法、轉場人物、對話承接、條件結果、英文通順與全頁一致，所有修改已同步至學習資料與音檔。
- 已核對 Step 4a。Article 的句數和提示面板數相同，各面板對應同一句的最終文字，英文與逐句音檔和 manifest 一致。用手機寬度確認初載及重整後收合、點句子能展開再收起、播放與查詞可獨立運作。用鍵盤確認箭頭可切換面板。
- 已複核正文中容易只聽懂字面意思的在地說法。對應提示有說清楚在該情境指什麼，並保留必要的語意範圍。
- 自 2026-12-03 起，已完成 Step 5a 的句內停頓掃描、候選複核與修正驗收，並記錄結果。
- 今日任務確實屬於出國旅遊的行前準備或旅途中情境；Article 的任務骨架採第一人稱現場視角，沒有再用固定第三人稱角色包住學習者台詞，真實英文輸入則保留自然人稱與語氣。
- Article 已分成到場讀資訊、開口行動、資訊改變 / repair 三段。增加篇幅時，補入會影響下一步的行動或資訊，並維持 A2 與正好 3 個新字。
- 全篇已使用口語縮寫；只有直接引用公告 / 規則 / 按鈕原文的句子保留書面完整型。
- 對話句佔全篇句數 60% 以上，旁白 40% 以下，且旁白沒有逐條唸出 Mission input snippet 已有的資訊。
- `staff` 台詞使用真實服務業口語；全篇有且只有 1 處「資訊藏在句中」的聽力挑戰句，其後緊接 repair 句與 10 字以內的簡短重述。
- 每個 `data-speaker` 在本篇只代表一個人；沒有出現「同一個聲音演兩個角色」。聲線全部取自 `assets/voices.json`。
- 若本篇有第二個服務方，該角色已用 `companion` 而不是共用 `staff`。
- 動詞已優先採用日常口語片語（`get off work` / `drop off` / `pick up` / `take back`），沒有殘留 `finish work`、`bring it to`、`collect` 這類書面說法。
- `Survival Lines` 區塊已產出 5 句，且 `vocabulary/core-phrases.json` 中對應句子的 `lastUsedOn` / `useCount` 已更新。
- 已選 2–3 個今日目標語塊，且至少 1 個支援開口、至少 1 個支援資訊判讀 / 搜尋。
- 每個目標語塊都已出現在 Article、Key Phrases、Role-play 的 `You` 回合與 Context Recall。
- 至少 1 個目標語塊已換到不同人物、地點或目的做跨情境提取。
- 三個 New Words 的例句都有自然搭配或短句框架；Q2 預設測自然用法，不考無關文法術語。
- Active Recall Quiz 仍只包含所有到期舊單字，Speaking Bridge 仍只使用 2–7 天前單字，沒有另建 Collocation SRS。
- AI 生成但拿不準的搭配、介系詞或語氣已用可靠字典或語料例句確認。

在 commit / push 前，必須先執行每日教材驗證腳本：

```bash
python3 scripts/validate_daily.py [日期]
```

驗證必須通過才可視為正式產出完成。此腳本會檢查：
- 必要 HTML 區塊是否存在。
- 2026-07-15 起的新教材是否包含 Mission 與 Role-play 區塊；舊小說頁面仍依歷史格式驗證。
- `article.mp3` 與 `sNN.mp3` 是否存在且非空。
- 2026-08-04 的三分鐘教材維持 165–195 秒；自 2026-08-05 起，`article.mp3` 的實際時長必須為 105–150 秒（1:45–2:30）。
- 自 2026-08-25 起，每個 Article 句子都有 `narrator`、`traveler` 或 `staff` speaker metadata，且當日正式教材至少同時使用三種聲線；正文不顯示 `Staff:`、`Me:` 前綴。
- 句子 `data-idx` 是否從 1 連續編號，並與逐句音檔一致。
- 頁面的 `voice-map` meta 是否涵蓋所有使用到的角色，且聲線與 `assets/voices.json` 完全一致。
- `Survival Lines` 區塊是否存在，且每個 `data-core-id` 都能在 `vocabulary/core-phrases.json` 找到。
- Context Recall 題目是否有 `data-sentence-id`、自評按鈕，並與 `vocabulary/sentences.json` 對齊。
- `ability_map.json` 是否有當日 session。
- 今日新字是否存在於 `vocabulary/learning.json`，且 Speaking Bridge 沒有使用今日新字。
- 首頁是否連到今日頁。

若驗證失敗，先修正資料或頁面，不可跳過驗證。

#### 7c. git commit 並 push：

依專案 Git 規則核對工作區，只將本次教材相關檔案加入提交。推送後核對遠端分支與本機提交。

```bash
PROJECT_ROOT="$(git rev-parse --show-toplevel 2>/dev/null || pwd)"
cd "$PROJECT_ROOT"
git commit -m "Day [N]：[今日文章標題]"
git push
```

commit message 格式：`Day [累計天數]：[文章標題]`
例如：`Day 2：A Morning at the Café`

#### 7d. 推送到 `main` 後驗證公開網站

1. 在 GitHub Actions 找到這次提交對應的 `Deploy GitHub Pages`，等候部署完成並確認結果。
2. 實際開啟 `https://carryjone.github.io/english-learning/daily/[日期]/`，確認顯示當天的文章標題。檢查同一路徑下的 `article.mp3`、`s01.mp3` 與當天最後一句音檔都能載入。
3. 若部署失敗，查看失敗步驟與日誌。若部署時找不到 `github-pages` 發佈檔，且事後確認該次發佈檔已存在，可重跑該次部署，再檢查公開頁面與音檔。若部署成功後網址仍回傳 404，稍候再查。若仍無法確認，分別回報 Git 推送與網站上線的實際狀態。

---

### Step 8：最後輸出摘要

Step 7d 通過後，附上當天的公開練習網址。若公開網站尚未確認，摘要首行寫明已確認的進度與卡住的步驟。

```
✅ 今日學習材料已產生、推送並確認上線！

📁 路徑：./daily/[日期]/
🌐 index.html  - 今日學習頁面（含文章、單字、片語、測驗）
🔊 article.mp3 - 語音朗讀
⏱️ 主音檔時長：[實際分鐘與秒數；正式範圍 1:45–2:30]
☁️  GitHub     - https://github.com/CarryJone/english-learning
🔗 公開練習頁 - https://carryjone.github.io/english-learning/daily/[日期]/

🎯 今日任務：[任務名稱]
📚 今日新增單字：[列出單字]
🔗 今日片語：[列出片語]
📅 累計學習天數：[N] 天
```
