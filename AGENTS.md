# AGENTS.md — english-learning 專案規則

## 專案性質

- 這個專案的主 runtime 是靜態網站。
- 不要把它當成需要 build 的 Node / Python app。
- 可執行入口以靜態 HTML 與本機 HTTP server 為主。

## 英文學習材料產出規則

- 只要需求涉及「每日英文學習材料」、「英文練習頁」、「正式學習內容產出」，第一步必讀：
  - `.ai/daily-english-learning/SKILL.md`
- 自 2026-07-15 起，正式每日內容預設採「任務型情境英文」模式；文章主體要服務真實出遊溝通與英文網路查資料，不再自動產出連載小說。
- 自 2026-08-03 起，後續正式教材統一以「出國旅遊」為總體情境；英文資訊判讀、搜尋與教學步驟也必須連結行前準備或旅途中會遇到的真實需求。
- Article 的任務敘事預設採第一人稱現場視角，讓學習者能直接跟讀並套用 `I / my` 句型；公告、菜單、訂房規則、網站文字與工作人員說法保留自然語氣，mini dialogue 以內部 speaker metadata 標示說話者。不可為了第一人稱而改寫真實輸入，也不要再以固定第三人稱主角包住整段對話。
- 自 2026-09-11 起，正式 `article.mp3` 目標時長為 1 分 45 秒到 2 分 30 秒（105–150 秒）。以約 250–290 字、28–36 個短句與任務對話構成；對話比例提高會自然拉長時長，屬預期。保留自然 A2 語速與每天正好 3 個新字。
- Article 對話正文不顯示 `Staff:`、`Me:` 等角色前綴；以內部 speaker metadata 區分角色，完整朗讀與逐句音檔必須依角色使用不同英文聲音。
- **角色與聲線的唯一事實來源是 `assets/voices.json`**，任何 session 都不可在腳本裡自行寫死聲線或發明角色名稱。目前定義：`narrator`＝Jenny（旁白）、`traveler`＝Aria（我）、`staff`＝Guy（主要服務方）、`companion`＝Brian（本篇第二個說話者，選用；可以是同行朋友，也可以是第二個場景的另一位服務人員）。**同一篇內一個 role 只能代表一個人**；出現第二個服務方時必須用 `companion`，不可讓兩人共用 `staff`，旁白仍要在切換前點名。一篇最多 4 個聲線，若同時需要朋友與第二個服務方就得重構情境。要改聲線先改該 JSON，再同步 `.ai/daily-english-learning/SKILL.md` 的 3a.2 與本檔。
- 自 2026-09-11 起，Article 必須聽起來像真人講話，不是課文朗讀。三條硬規則：① 全篇使用口語縮寫（`it's`、`can't`、`don't`、`there's`、`we've got`），只有引用公告 / 規則 / 按鈕原文的句子保留書面完整型；② 對話句至少佔全篇 60%，旁白最多 40%，且旁白不可逐條唸出 Mission input snippet 已有的價格、時間、規則、步驟；③ 工作人員台詞使用真實服務業口語，每篇有且只有 1 處「資訊藏在句中」的聽力挑戰句，其後緊接 repair 句與 10 字以內的簡短重述；④ 動詞優先選日常口語片語而非標準單動詞（`get off work` 不用 `finish work`、`drop off` 不用 `bring it to`、`pick up` 不用 `collect`），但不可為了口語而選少見俚語。細節以 `.ai/daily-english-learning/SKILL.md` 的 3a.1 為準。
- `The Blue Receipt` 第一季已於 Episode 18 封存。除非使用者明確要求回顧或續寫小說，否則不要讀取或更新：
  - `.ai/serial-story/SERIES_BIBLE.md`
  - `.ai/serial-story/SEASON_1_OUTLINE.md`
  - `.ai/serial-story/STYLE_GUIDE.md`
  - `.ai/serial-story/CONTINUITY_LOG.md`
- 任務型教材每篇必須有一個可驗收的 real-life mission、一份短英文資訊輸入、一段可開口的 Role-play，以及中文情境到英文的主動提取。
- 任務型教材的每週平衡為：旅行開口 3 天、英文資訊判讀 2 天、整合任務 1 天、SRS 與模擬複習 1 天；每日仍可同時帶入另一個能力。
- 正式學習結構維持原樣並新增 Mission、Role-play；Article、New Words、Key Phrases、Quiz、Active Recall Quiz、Speaking Bridge、Context Recall、Learning Tips、Review Words、完整音檔與逐句播放都不可省略。
- 自 2026-09-11 起新增 `Survival Lines` 核心句訓練區塊（Speaking Bridge 之後、Role-play 之前）：每天從 `vocabulary/core-phrases.json` 抽 5 句旅行核心句，看中文情境、倒數 5 秒後才顯示答案，練「反射夠不夠快」。清單與 `assets/core/*.mp3` 是**共用資產，音檔不用每天重生**；第二批句子用 `activateOn` 設為 2026-10-01，時間到自動加入輪替，不需人工開啟。細節見 SKILL 3h.1。
- `New Words` 負責先學；`Active Recall Quiz` 負責複習前面已學過且依 SRS 到期的單字。不可用只列出今日新字的獨立區塊取代 Active Recall Quiz。
- 正式產出必須依上面那份 SKILL 的流程執行，不可自行簡化成 demo。
- 正式產出的核心目標不是「每天有一篇英文」，而是讓學習者逐步更能：
  - 在旅行中開口、聽懂、應對
  - 在網路上看懂英文標題、提示、教學內容與搜尋結果
- `profile.json.lastTopic` 在新模式固定為 `mission`，不再使用 `daily / travel` 二選一硬輪替；內容依每週任務平衡與最近訓練能力安排。
- 任務題材應主動分散到機場、入境、交通、問路、旅館、點餐、購物、付款、改票、求助，以及旅行相關搜尋結果、教學步驟、評論與規則，不可長期停留在同質故事或一般居家情境。
- 每篇資訊輸入必須讓學習者找出至少 2 個可驗收資訊，例如時間、地點、價格、限制、下一步或所需條件。
- 文章、片語、單字應優先選高頻、口語、能立即套用的日常英文，不要為了湊題材或湊單字而犧牲自然度。
- 自 2026-12-15 起依正式 SKILL 3b 選字。每天 3 個新詞頭，至少 2 個在美式 Oxford 3000 內，其中至少 1 個 A1–A2。排除 SRS 舊字及已知字，新制最近 30 篇以 80% 核心字為目標。規劃時用 `python3 scripts/oxford.py 候選字 …` 查核，產出後執行每日驗證。
- 每篇從 Key Phrases 選 2–3 個「今日目標語塊」：高頻且要開口的字做主動產出，較低頻但任務必要的字先做辨識；目標語塊必須貫穿 Article、Key Phrases、Role-play 與 Context Recall，詳細規則以正式 SKILL 為準。
- 每日內容至少要讓學習者明確帶走：
  - 1 句旅行或外出時可直接套用的句子
  - 1 個查資料時看得懂或搜得到的關鍵說法 / 片語
- 若某篇文章雖然簡單，但做完後難以回答「這能幫學習者在哪個真實場景更會用英文」，視為題材命中率不足，下一篇應主動修正。
- 若使用者要求「先看成果」，預設理解為：
  - 要看正式格式成果
  - 不是隨意設計的簡化版頁面
- 若真的只要 demo / 草稿，必須是使用者明確指定。

- 自 2026-12-28 起依 SKILL 3l，每個 Article 收合面板保留原提示並補完整句型拆解、公式及中英替換例句。每日於 Survival Lines 與 Role-play 之間放 Sentence Matrix，精選正好 2 個句型，四欄至少兩欄可換，各四選一。規劃前同步 `vocabulary/patterns.json`，沿用穩定 id，保留句型 SRS 進度。用 `assets/matrix.js`、`assets/matrix.css` 和現有 SentenceSrs，驗證互動與每日資料再發布。

## 正式產物最低要求

- 每次 Article 完稿後，必須先通讀整篇，確認因果合理、場景與人物連貫、對話接得上、英文自然通順，再生成音檔。依 `.ai/daily-english-learning/SKILL.md` 的「文章合理性與通順審查」逐項檢查，修正後再讀一次。
- 解決方案必須實際處理前文問題，所有轉場與新需求須有明確交代。不得為了放入今日單字、語塊或複習字而拼接不相關情節。內容修改時同步檢查 Mission、Role-play、Quiz、Context Recall、學習資料與音檔。
- 格式、資料與音檔驗證通過後，仍須完成文章內容審查，兩者均通過才可上傳。

- 正式學習材料至少要包含：
  - `index.html`
  - `article.mp3`
  - `s01.mp3` 到 `sNN.mp3`
- HTML 結構必須包含完整區塊：
  - Article
  - New Words
  - Key Phrases
  - Quiz
  - Active Recall Quiz
  - Speaking Bridge
  - Context Recall
  - Mission
  - Role-play
  - Learning Tips
  - Review Words
- 不可省略音檔。
- 不可省略逐句播放結構。
- Article 每句須提供預設收合的中文翻譯與學習提示，點句子或箭頭展開。撰寫、互動與驗收規格見 `.ai/daily-english-learning/SKILL.md` Step 4a。

## 資料來源優先順序

- 正式內容規格：以
  `.ai/daily-english-learning/SKILL.md`
  為準。
- 複習資料現況：以
  `vocabulary/learning.json`
  為準。
- 學習者狀態：以
  `profile.json`
  為準。
- 若 `daily/*.html` 與 `vocabulary/learning.json` 衝突：
  - 以 `learning.json` 現況為 source of truth
  - 不要直接照抄舊 daily 頁內容

## Review / Bridge 規則

- 只要要產出「今天」的正式教材，開始規劃前先同步最新 SRS 資料：
  - 先 `git fetch`，並確認本地 `vocabulary/learning.json` 已包含遠端最新提交
  - 若遠端有較新的 SRS 更新，先同步到本地後，再生成當天的 Review Quiz、Review Words、Speaking Bridge
- 不可用過期的本地 `learning.json` 直接產出當天教材，否則會讓 review 單字重複或狀態錯誤。
- Review Quiz、Review Words、Speaking Bridge 都必須從 `vocabulary/learning.json` 即時生成。
- 不要直接複製既有某一天頁面中的 review 內容。
- Speaking Bridge 不可使用今天剛新增的新單字，應依正式 SKILL 規則從 2–7 天前的單字中挑選。
- Speaking Bridge 的新情境若可選，優先偏向旅行口說、外出互動、資訊確認，而不是再次回到居家整理情境。
- 正式 SKILL 模板已搬到專案內 `.ai/daily-english-learning/SKILL.md`，後續以這份本地模板為主。

## 連載小說記憶規則（僅限使用者明確要求續寫時）

- 只有使用者明確要求產出連載 episode 時，才必須更新 `.ai/serial-story/CONTINUITY_LOG.md`。
- 若新增穩定設定、角色或故事規則，優先更新 `.ai/serial-story/SERIES_BIBLE.md` 或 `.ai/serial-story/STYLE_GUIDE.md`。
- 若只是每日事件、伏筆、下一集接點，寫入 `CONTINUITY_LOG.md`，不要塞進 `AGENTS.md`。
- 若使用者要求調整小說方向，先討論並更新 serial story 文件，再產出新 episode。

## 驗證與音檔

- **2026-10-15 語音優先順序（使用者指定）**：每次正式產出先測原本 `edge_tts`，成功就使用 Microsoft 聲線；失敗才改用本機 Kokoro。不可沿用昨天故障的結論直接跳過測試。設定以 `assets/voices.json` 的 `defaultProvider=edge`、`fallbackProviders=[kokoro]` 為準；這是產出流程規則，現有 Kokoro 腳本是明確指定的備援入口，尚非自動切換器。
- 測試至少涵蓋當篇必用的 narrator／traveler／staff：取各角色一個當篇短句，聲線讀取 `roles.voice`，RATE 讀取 providers.edge.rate；檢查檔案可解碼。sandbox 網路限制先以適當權限重試；服務 403／逾時／無音訊等失敗，記錄原因後用 Kokoro。不得無限重試或改弱驗收。
- 若 edge 完整生成途中失敗，整篇完整與逐句音檔統一改用 Kokoro，不混用不相符的聲線宣告；頁面 audio-provider／voice-map 必須反映實際產出。角色與聲線唯一來源仍是 voices.json：edge 用 roles.voice，Kokoro 用 roles.kokoroVoice。角色唯一性與最多四聲線規則不變。
- 使用 Kokoro 備援時，執行 `.venv-tts/bin/python scripts/generate_daily_kokoro.py [日期]`；設定步驟見 `scripts/KOKORO.md`。頁面必須有 `audio-provider=kokoro` 與匹配的 `voice-map`。edge 的 `RATE=-10%` 不直接等同 Kokoro speed；本機依實際時長採 `speed=0.8`，以 JSON 為準。
- 2026-10-13 使用者要求加長句間停頓：Kokoro 同角色 0.15／換人 0.25／段落切換 0.4 秒，設定在 providers.kokoro.pauses；逐句音檔不加額外停頓。
- 自 2026-12-03 起，正式教材音檔發布前須依 `.ai/daily-english-learning/SKILL.md` Step 5a 掃描與複核句內停頓，修正被切開的語塊並驗證最終音檔。
- 舊每日頁與共用核心句音檔維持原聲線，不批次重生。無 provider meta 的歷史頁按 edge 驗證。

- 音檔生成使用 `edge_tts` 時，若失敗，優先檢查：
  - `edge_tts` 是否可 import
  - 網路是否被 sandbox 擋住
  - 是否需要提升權限執行
- 若要驗證本機 HTTP server，可注意 sandbox 對 localhost / loopback 可能有限制。

## Git 上傳與權限錯誤處理

- 本專案上傳優先使用本機 Git 與既有 SSH remote；先用 `git remote -v` 確認實際設定，不自行更換 remote、認證方式或憑證。已驗證的 remote 為 `git@github.com:CarryJone/english-learning.git`。
- 使用者要求上傳時，先檢查工作區與必要驗證，再提交本次相關檔案；不要使用 `git add .` 將無關或未確認的檔案一併提交。每日教材仍須遵守正式 SKILL 的驗證與 commit message 規則。
- 遇到 `.git/FETCH_HEAD: Operation not permitted`、`.git/index.lock` 無法建立等錯誤，先判斷是否為 sandbox 寫入限制，不直接認定為 GitHub 帳號無權限。若平台允許申請提升執行權限，透過正式核准機制重試該必要 Git 操作；不得繞過核准或修改檔案權限來規避限制。
- 遇到 `Could not resolve hostname` 等 DNS／連線錯誤，先檢查是否為 sandbox 網路限制；若平台允許，透過正式核准機制重試。核准後仍失敗，才依實際錯誤調查網路或 SSH 設定，不直接推論 SSH 金鑰失效。
- 不因本機 Git 在 sandbox 內失敗就直接改用 GitHub 整合 API。需要改用整合時，先確認其具備目標 repository 與操作的寫入能力；`403 Resource not accessible by integration` 表示該整合操作被拒絕，不能據此推論本機 SSH 也無法推送。使用者同意操作與 GitHub 整合憑證權限是兩個獨立條件。
- 若平台不提供提升權限、核准被拒絕或重試仍失敗，明確回報失敗的命令、管道、錯誤與已嘗試步驟，不反覆重試、不宣稱上傳成功，也不要求使用者無依據地擴大 GitHub 權限。
- 推送前先確認遠端是否有新提交，妥善整合並保留 SRS 與使用者變更；不得以 force push 覆蓋。推送成功後，以 `git ls-remote origin refs/heads/<實際分支>` 與本機 `git rev-parse HEAD` 核對提交；無法核對時應說明驗證限制，不能只依本機追蹤分支宣稱遠端一致。
- 每日教材推送到 `main` 後，須依正式產出流程的 Step 7d 確認 GitHub Pages 部署成功，並實際檢查當天的公開頁面與音檔，通過後才能回報「已上線」。
- 本節是工作流程規範，不會自行解除 sandbox、網路或整合權限限制；不同 session 仍須依其實際可用能力執行。

## 補充

- 本專案目前沒有 `README.md`，不要假設 repo 內已有完整操作說明。
- `SESSION_LEARNINGS_2026-04-02.md` 是歷史背景筆記，可能包含已過時路徑；正式規則一律以本檔與 `.ai/daily-english-learning/SKILL.md` 為準。
