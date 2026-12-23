# 專案當前狀態
> 用途：短期狀態與下一步接手資訊。
> 注意：本檔不是開發規則；正式規則請看專案 `AGENTS.md`、`.ai/DECISIONS.md` 或指定的 `SKILL.md`。
> 最後更新：2026-12-23
## 目前目標
- 維持靜態網站架構，將每日教材發展成以真實任務、可重用語塊、主動提取與 SRS 為核心的個人英文訓練系統。
## 目前進度
- [x] Day 178（2026-12-23）Can I Enter the Greenhouse Now?（M4）。33 句、285 字、71 個提示、115.295 秒，choose／online／enter、3 到期字、4 Bridge、10 Context Recall、5 核心句。核對免費預約、時段圖例與提早入場條件，補齊第 1、5 句提示。城堡盲聽 28.081 秒。Edge 四角色 403，使用 Kokoro。Step 5a 掃描 34 檔，13 處為語意停頓、句界或換人。100 項驗證、35 MP3 解碼、逐句與全文對齊、手機及鍵盤操作通過。
- [x] Day 177（2026-12-22）Does This Camera Belong to You?（M3）。34 句、267 字、67 個提示、108.924 秒，color／show／belong、6 到期字、4 Bridge、10 Context Recall、5 核心句。核對車站網頁、相機特徵、證件與簽名位置；飯店找傘盲聽 25.916 秒。Edge 四角色 403，使用 Kokoro。Step 5a 掃描 35 檔，11 處為分句、句界或換人。100 項驗證、36 MP3 解碼、逐句與全文對齊、手機及鍵盤操作通過。
- [x] Day 176（2026-12-21）Why Is the Cake on Here Twice?（M3）。32 句、268 字、69 個提示、109.130 秒，check／twice／fix、68 到期字、4 Bridge、10 Context Recall、5 核心句。核對菜單與重複計費，區分 roll 餐包和複習義滾動。租車盲聽 26.899 秒。Edge 四角色 403，使用 Kokoro。Step 5a 掃描 33 檔，14 處為分句、換人或尾白。100 項驗證、34 MP3 解碼、逐句與全文對齊、手機及鍵盤操作通過。
- [x] Day 175（2026-12-17）Can I Move to a Quieter Room?（M2）。32 句、273 字、108.157 秒，quiet／noisy／move、19 到期字、4 Bridge、10 Context Recall、5 核心句。核對酒吧演出時間、換房樓層、費用與房卡交接，餐廳換桌盲聽 25.331 秒。Edge 四角色 403，使用 Kokoro。Step 5a 掃描 33 檔，15 處候選，修正第 17 句後重掃 14 處為分句、換人或尾白。100 項驗證、34 MP3 解碼、逐句與全文對齊、手機及鍵盤操作通過。
- [x] Day 174（2026-12-16）Can I Still Catch the Last Ferry?（M1）。32 句、268 字、107.730 秒，last／catch／leave、15 到期字、4 Bridge、10 Context Recall、5 核心句。調整開頭與結尾旁白，核對末班船登船截止、出發時間、回程票和更換登船口後的動線。機場巴士盲聽 26.433 秒。Edge 四角色 403，使用 Kokoro。Step 5a 掃描 33 檔，10 處皆為分句、句界或換人。100 項驗證、34 MP3 解碼、逐句與全文對齊、手機及鍵盤操作通過。
- [x] Day 173（2026-12-15）完成 Can You Drop Me Off Near the Hotel?（M1）。32 句、264 字、106.846 秒；5 到期字、4 Bridge、10 Context Recall、5 核心句。核對車站北出口、付款方式、行人專用街及替代下車點，語塊轉移到博物館。水族館接駁盲聽 27.851 秒。Edge 四聲線 403，使用 Kokoro。修正第 17 句重音標色影響讀稿，重生成逐句及全文；Step 5a 重掃 33 檔，9 處皆為分句、句界或換人。改用 Oxford 3000 索引（scripts/oxford.py）及首頁進度，新字 street、drop、spot；保留已同步的 5 筆複習結果。100 項驗證、34 個 MP3 解碼、逐句與全文波形對齊、手機與鍵盤互動通過。
- [x] Day 172（2026-12-14）完成 What Should I Bring to the Cooking Class?（M4）。32 句、267 字、106.564 秒；57 到期字、4 Bridge、10 Context Recall、5 核心句。核對鞋頭規定、抵達時間、圍裙及手機出示訂位代碼，語塊轉移到獨木舟活動。遊船報到盲聽 27.954 秒。Edge 四聲線 403，使用 Kokoro。Step 5a 掃描 33 檔，10 處候選均為分句、句界或換人。98 項驗證、34 個 MP3 解碼、逐句與全文波形對齊、手機與鍵盤互動通過。
- [x] Day 171（2026-12-11）更新為 Same Size, Bigger Pack（M3）。34 句、270 字、107.817 秒。正文用 pharmacy、bandages for blisters、counter，盲聽用 bus、checkout counter（27.236 秒）。逐句提示補充 chemist’s 與 blister plasters 的英式用法。核對小盒缺貨、大盒同尺寸 8 片 £5。保留當日 15 題複習及既有 SRS。沿用 Kokoro，重生成正文第 2／3／17／28／34 句、全文與盲聽。Step 5a 掃描 35 檔，11 處均為語意或換人邊界。98 項驗證、36 個 MP3 解碼及手機、鍵盤互動通過。
- [x] Day 170（2026-12-10）完成 Is It Made with Vegetable Broth?（M2）。34 句、264 字、112.893 秒。25 到期字、4 Bridge、10 Context Recall、5 核心句。通讀核對紅蘿蔔湯用雞高湯、番茄湯用蔬菜高湯、£6 附麵包及內用；語塊轉移到義大利麵、買圍巾與租腳踏車。Step 4a：34 則收合提示與音檔逐句對齊，手機觸控及鍵盤通過。火車外帶盲聽 27.687 秒；edge 試播 403，使用 Kokoro。Step 5a 掃描 35 檔，10 處候選均為分句、句界或換人。98 項驗證、36 個 MP3 解碼與 375／390px 互動通過。
- [x] Day 169（2026-12-09）完成 Ring the Bell for Oak Lane（M1）。34 句、265 字、106.468 秒。14 到期字、4 Bridge、10 Context Recall、5 核心句。通讀核對招呼站規則、過石橋按鈴、提示燈和過馬路至花園，語塊轉移到露營地接駁與旅館櫃檯。Step 4a：34 則收合提示與音檔逐句對齊，手機觸控及鍵盤通過。市集公車改站盲聽 27.752 秒；edge 試播 403，使用 Kokoro。Step 5a 掃描 35 檔，初篩 12 處；改寫盲聽第 3 回合後重生成，重掃 11 處皆為分句、句界或換人。98 項驗證、36 個 MP3 解碼與 375／390px 互動通過。
- [x] Day 168（2026-12-08）完成 Do the Wheels Count?（M4）。33 句、287 字、115.047 秒。3 到期字、4 Bridge、10 Context Recall、5 核心句。通讀核對模擬尺寸規則、輪子和把手、把外袋外套穿上後重測；語塊轉移到寄物櫃、火車行李架與郵局。博物館寄物盲聽 27.766 秒。edge 試播 403，使用 Kokoro。Step 5a 掃描 34 檔，初篩 10 處；改寫第 8 句後重建全文並核對波形，重掃 9 處皆為正常分句、句界或換人。98 項驗證、35 個 MP3 解碼與 375／390px 互動通過。
- [x] Day 167（2026-12-07）完成 A Quick Fix for My Suitcase（M3）。35 句、275 字、111.204 秒。38 到期字、4 Bridge、10 Context Recall、5 核心句。通讀核對鎖緊輪子、15 分鐘、£5 和試拉結果，語塊轉移到眼鏡維修、旅館列印與機場取貨。手錶維修盲聽 27.795 秒。edge 試播 403，使用 Kokoro。Step 5a 掃描 36 檔；初篩 12 處，改寫第 35 句消除內部停頓，同步重建全文並核對波形。重掃 11 處皆為分句、句界或換人。98 項驗證、37 個 MP3 解碼與 375／390px 互動通過。
- [x] Day 166（2026-12-04）完成 A Jacket for the Rain（M2）。35 句、281 字、108.936 秒。19 到期字、4 Bridge、10 Context Recall、5 核心句。通讀核對藍色小號袖子過短、黑色中號同價、口袋拉鍊可關，語塊轉移到試戴帽子及租安全帽。遮陽帽盲聽 27.571 秒。edge 試播 403，使用 Kokoro。Step 5a 掃描 36 檔，10 處候選經音素對齊複核（正文第 1／14 句分句、盲聽 3 處句界與 5 處換人），修正 0 處。完整朗讀對應位置、98 項驗證、37 個 MP3 解碼與 375／390px 互動通過。
- [x] Day 165（2026-12-03）完成 The Front Half Goes to the Airport（M1）。33 句、約 290 字、115.665 秒。16 到期字、4 Bridge、10 Context Recall、5 核心句。通讀核對前半段 A–D 去機場、D 門故障改從 C 上車及分岔時留在車上。直達公車盲聽 28.299 秒。edge 試播 403，使用 Kokoro。Step 5a 掃描 34 檔，9 處候選經音素對齊複核（正文第 14／15／17 句分句、盲聽 1 處句界與 5 處換人），皆符合語意邊界，修正 0 處。完整朗讀對應位置、98 項驗證、35 個 MP3 解碼與 375／390px 互動通過。
- [x] `The Blue Receipt` 已於 2026-07-14 Day 76 封存；正式內容為 `mission-based`，不可自動續寫 Episode 19。
- [x] Day 77–178 已完成一百零二篇任務型教材；自然口語規則、多聲線與 Survival Lines 自 Day 117 起為常態流程。
- [x] 正式教材格式：角色／聲線以 `assets/voices.json` 為準（新頁依 kokoroVoice（af_sarah／af_heart／am_michael／am_fenrir）；歷史 edge 聲線保留，一篇最多 4 個且一個 role 只能代表一個人）、正文不顯示角色前綴、主音檔 1:45–2:30、每天正好 3 個新字、2–3 個目標語塊貫穿 Article / Key Phrases / Role-play / Context Recall。
- [x] 主播放器支援 `0.75× / 1× / 1.25×`；Day 112 起可切換視覺句子重音。Mission、資訊輸入、Role-play、Context Recall、能力地圖、單字／句子 SRS 與音檔流程均已接通；未新增 Collocation SRS。
- [x] 2026-09-10 的長期決策（自然口語三規則＋口語片語、角色聲線契約、音檔 105–150 秒、Survival Lines）已寫入 `.ai/DECISIONS.md`；細節以 SKILL 3a.1 / 3a.2 / 3h.1 為準。
- [x] Survival Lines：`vocabulary/core-phrases.json` 34 句（34 句自 2026-10-01 全數啟用，第二批 16 句已自動加入），選句用 `scripts/pick_core_phrases.py`，音檔在 `assets/core/` 不需每天重生。
## 驗證狀態
- [x] 使用者回饋句子太黏：Kokoro 停頓已改為同角色 0.15／換人 0.25／段落 0.4 秒；語速 0.8 不變，98 checks 與 33 MP3 解碼通過。
## 目前 Blocker：無；Day 178 本機驗證通過；提交紀錄以 git log 為準。
## 已知問題
- Day 112 及更早的每日頁在 390px 下，Review Words 表格仍會造成約 13px 橫向溢位（共用 CSS 既有問題）。Day 113 起在當日頁加 `.review-table` 窄螢幕規則規避，尚未回頭修正舊頁。
- Day 120 起把該規則的欄寬由 26/15/37/22% 調成 30/17/31/22%、縮小左右內距：19 個複習字時「詞性」欄原本會把 `adv./adj.` 拆成一字一行、長單字斷在字中間。只影響 Day 120 之後（以前一天頁面為模板）的新頁。
- `validate_daily.py` 檢查「今日新字 `nextReview` = 建立日 +1」，學習者複習後日期會往後推，因此**任何頁面只能在建立當天通過驗證**。既有設計問題，尚未處理。
- 首頁學習記錄缺 `daily/2026-07-28/`（Day 85 `Reporting a Damaged Suitcase`）：121 筆連結對應 122 個資料夾。既有問題，尚未處理。
## 下一步
- 2026-10-15 使用者指定每次先試 edge_tts，失敗才用 Kokoro；voices.json、AGENTS、正式 SKILL 已同步。今日重測回傳 403，教材繼續使用已驗證的 Kokoro 音檔。
- **2026-09-18 學習者回饋**：同一篇重複跟讀、聽到很熟，但隔兩天再聽幾乎完全聽不懂，覺得失落。對照 SRS：單字 Active Recall 近 9 次 177/178 答對，卡點在聽力解碼（縮寫、連音、語速），不是字彙。已提出兩案待使用者決定：① 新增「聽力回聽」區塊（抽 2–7 天前原音先盲聽再看字，納入間隔複習）；② 主音檔句間停頓出學習版。決定前不改 SKILL。
- Kokoro 句間停頓已依使用者回饋確定為 0.15／0.25／0.4 秒，voices.json 與正式 SKILL 已同步。
- 若聽力仍低於約六成，優先減少資訊密度與陌生搭配，不直接降低自然 A2 語速。
- 到期量波動大：Day 118 有 43 題、Day 119 只有 3 題、Day 120 有 19 題、Day 121 有 14 題、Day 122 有 10 題；Day 126 升至 66 題並已全數收錄。依正式 SKILL 不可省略到期字，後續評估 Active Recall 的呈現方式。
- Speaking Bridge：同 reviewCount 層級中優先選尚未入選過的字，其次補「明天就離開 2–7 天視窗」的字；rc 較低的字即使前一天剛入選仍優先，Lv.2 必須換新情境。若要改成硬性「不得連續入選」，需先更新 SKILL。
- 到期字若與當天題材不合，依 SKILL「不要為了故事連貫硬塞」只融入自然的 2–3 個，其餘照常進 Active Recall 與 Review Words。
- 每篇維持 2–3 個目標語塊（至少 1 個開口、1 個資訊判讀，至少 1 個跨情境）；每日頁必須通過 `python3 scripts/validate_daily.py [日期]`。
- Kokoro 音檔產生器已收進 scripts/；首頁缺漏的 Day 85 仍待補。
## 活躍工作區
- 本機音檔：scripts/generate_daily_kokoro.py、scripts/KOKORO.md；設定 assets/voices.json。環境 .venv-tts/、模型 .tts-cache/ 已 gitignore。新頁 audio-provider=kokoro，舊頁按 edge 驗證。
- `daily/2026-12-23/`、`index.html`、`profile.json`、`ability_map.json`
- `vocabulary/learning.json`、`vocabulary/sentences.json`、`vocabulary/core-phrases.json`
- `.ai/daily-english-learning/SKILL.md`、`assets/voices.json`、`scripts/pick_core_phrases.py`、`scripts/validate_daily.py`
