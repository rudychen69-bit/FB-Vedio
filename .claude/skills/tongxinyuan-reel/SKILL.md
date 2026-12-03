---
name: tongxinyuan-reel
description: 同心園日照中心（小陳主任，品牌 tongxinyuan）的標準短影音流程：使用者只給一個主題，就照第一支影片〈長照補助怎麼申請〉定下的標準，從查資料、寫腳本、使用者自己錄音、剪頭尾空白、對時間點、分鏡、做動畫（森林綠、步驟流程圖風格），到加速 1.3 倍＋背景輕音樂輸出。當使用者說「做一支影片，主題是＿＿」「照上次的標準做」「同心園的影片」，或只丟一個長照、銀髮健康、日照相關的主題時使用。
---

# 同心園標準短影音（tongxinyuan-reel）

這是 reel-pipeline ＋ broll-video 的**同心園專用版**，把第一支影片（`projects/ltc-subsidy-apply/`）使用者確認過的做法固定下來。
底層步驟、規則仍照那兩個技能；這份只寫「同心園要怎麼做」和「上次踩過的坑」。

**每一步做完都停下來，等使用者確認才往下**（CLAUDE.md 規定）。使用者只給主題，不代表可以一路做到底。

## 開工前必讀

| 檔案 | 用途 |
|---|---|
| `brands/tongxinyuan/voice.md` | 自我介紹、受眾、立場、行動呼籲對照表 |
| `brands/tongxinyuan/brand.md` | 森林綠配色、畫面偏好、影片預設（1.3 倍＋輕音樂） |
| `brands/tongxinyuan/compliance.md` ＋ `.claude/skills/broll-video/references/compliance.md` | 守則與禁用詞（寫腳本、分鏡、交付前各掃一次） |
| `brands/tongxinyuan/references/fee-table.md` | 收費表（用到金額前先問使用者是不是最新版） |
| `projects/ltc-subsidy-apply/` | 完整範例：腳本、分鏡、出處、composition 都在這 |

## 流程

```
主題 ─▶ ① 查資料＋腳本 ─▶ ② 使用者錄音 ─▶ ③ 剪空白＋對時間點 ─▶ ④ 分鏡 ─▶ ⑤ 動畫 ─▶ ⑥ 1.3 倍＋輕音樂輸出 ─▶ ⑦ 說明文字
   （停）              （停）           （停：字幕版本、剪不剪）   （停）    （停：看成品）            （停）
```

### ① 查資料＋寫腳本（照 reel-pipeline 步驟 ①）

1. 專案資料夾 `projects/<英文小寫-連字號>/`，`project.json` 的 CTA 從 `brands/tongxinyuan/cta.json` 複製；如果這支影片適合別的行動呼籲（看 voice.md 的對照表），提出建議讓使用者選。
2. **先查官方資料**：衛福部、苗栗縣政府（縣府長照中心已改制為「長期照護處」，寫單位名稱時要確認）、1966。網路懶人包只當線索，數字以官方為準。不用其他機構的圖（例如別家的流程圖），要畫就照官方資料自己畫。
3. 三個開頭（`ig-reel/hooks.json` 改寫成台灣口語）。第一支選的是「家屬原話提問」：「主任，長照補助到底要去哪裡申請？」這題我每個禮拜都會被問。→ 這類**家屬會真的問的話**最對使用者的味，優先推薦。
4. 全文結構（使用者確認過的版本）：
   - 家屬提問開場 → 「這題我每個禮拜都會被問」
   - 用「首先／接著／最後」講步驟（**不要混用「第四步」**）
   - 數字一句一個（例：一般戶 16%、中低收入戶 5%、低收入戶不用另外自費）
   - 一句安撫情緒（例：照顧這件事，家人不用一個人扛）
   - 「我是苗栗同心園日照中心的小陳主任」
   - CTA 提問＋留言關鍵字
   - 目標 40～50 秒（加速前）；一句不超過 4 秒
5. 檢查：
   ```bash
   python3 .claude/skills/reel-pipeline/scripts/zh-beats.py projects/<名稱>/script/script.txt \
     --cps 5.5 --target 45 --keyword <關鍵字> \
     --extra "保證|一定|零風險|治療|治癒|根治|療效|逆轉|預防失智|不會跌倒|返老還童|最好的|第一名|苗栗第一|唯一"
   ```
   （禁用詞用「第一名|苗栗第一」不用「第一」，不然「第一步」會被誤判。）
6. 存 `script/script.txt`、`script/on-screen.md`、`script/sources.md`，給使用者看。使用者常會**自己改幾句**再貼回來：照他的版本存，只提出明顯的小問題（多字、步驟說法不一致、句子太長），讓他決定改不改。

### ② 使用者錄音

- 使用者固定**自己錄音**（不用無聲版）。給「可以直接複製」的錄音腳本＋提醒：語音備忘錄、安靜房間、句間停半拍、**語速輕快一點**（第一支第一次錄了 72 秒，太長）。
- 腳本在錄音後才改 → 字幕會對不上，要請他**照新腳本重錄**，舊檔移到 `inputs/old/`。
- 錄音檔會直接上傳到對話（`/root/.claude/uploads/...`），複製成 `inputs/voice.m4a`。

### ③ 剪空白＋對時間點（照 broll-video 步驟 1）

1. 先跑一次 `transcribe.py` 看品質與差異，列「腳本 vs 實際講的」對照表（電腦聽錯的字，例如「市話→視化」「小陳→小城」，說明不用處理）。
2. 問兩件事：**字幕照腳本還是照實際講的**（第一支選照腳本）、**頭尾空白要不要剪**（第一支選剪）。
3. 要剪：
   ```bash
   python3 .claude/skills/tongxinyuan-reel/scripts/trim-silence.py projects/<名稱>
   python3 .claude/skills/broll-video/scripts/transcribe.py projects/<名稱>/inputs/voice.m4a \
     --transcript projects/<名稱>/inputs/transcript.txt --out projects/<名稱>/storyboard/timing
   ```
   再把音檔尾端補靜音到「最後一個字＋1 秒」（CTA 停留）：`ffmpeg -i voice.m4a -af "apad=whole_dur=<長度>" ...`

### ④ 分鏡（照 broll-video 步驟 2，第一支的畫面語言）

固定畫面語言（使用者喜歡的）：

| 句子 | 畫面 |
|---|---|
| 開場提問 | **全**：第 0 格就有兩行大標題（第二行用 `--r3t`），中間一張 💬 卡片＋問號徽章，下面白色膠囊（例「🙋 每週都被問」） |
| 轉折一句 | **小**：一張 `--r3` 大卡片＋大 emoji＋四個字（例「📞 一通電話」） |
| 步驟、流程 | **全**：「申請 4 步驟」這種**色條流程圖**。灰色色條先全部滑入，講到哪一步那條就亮成 `--r3`＋白色光圈，講過的變 `--r4`（完成）；補充資訊用白色膠囊放在色條右側 |
| 數字比較 | **小**：流程圖變暗，上面疊一張卡片，長條依序長出來；卡片底部註腳寫清楚「這個比例是什麼範圍內的」＋出處 |
| 選項、服務 | 流程圖下方三張小卡片依序彈出 |
| 私訊用圖卡 | `projects/ltc-subsidy-apply/handout/` 有 4 步驟和 10 步驟（蛇形）兩種範本，Playwright 截圖輸出 1080×1920 @2x |
| 情緒安撫 | **字**：只有字幕＋一個小 emoji（用 🫂，不要用 👨‍👩‍👧，Noto 字型裡會變成灰色方塊） |
| 「我是…小陳主任」 | **不做名牌卡**。放**完整流程圖的總結版**（全部完成色），當可截圖的資訊圖 |
| CTA | 照 `cta.md`：提問大字 → 白卡「💬 留言＋關鍵字膠囊」→ 下方領取說明 |

- 一個畫面只有一處白色強調：膠囊出現時，光圈淡到 45%。
- 標籤文字要短（色條上的膠囊 ≤ 8 個字），不然會蓋到色條的字（第一支的「2 級以上 可用補助」就蓋到了，改成「2 級以上可補助」）。
- 不加光圈強調自己的服務（例如「日照中心」卡片），避免像推銷。
- 逐字稿疑點照 compliance 規則列出，例如「自付 16%」要補「給付額度內」。

### ⑤ 動畫（照 broll-video 步驟 4）

```bash
cd projects/<名稱>
HYPERFRAMES_SKIP_SKILLS=1 npx -y hyperframes@0.9.19 init composition --resolution portrait \
  --audio inputs/voice.m4a --skip-transcribe --skip-skills --non-interactive
rm composition/AGENTS.md
cp ../../.claude/skills/tongxinyuan-reel/template/index.html composition/index.html   # 從同心園範本改
```

- 範本已經有：霞鶩文楷字型、四組配色主題（`<html data-theme="forest">` 是同心園標準）、流程圖、自付比例卡、服務卡、總結流程圖、CTA、動畫函式。改文字、秒數、`data-duration`，不需要的畫面整段刪掉。
- 秒數一律取自 `timing/words.json`（**加速前**的時間；加速在⑥才做）。
- 光圈移動用 `y`（transform），不要動 `top`（lint 會報錯）。
- 色條狀態顏色從 CSS 變數讀（`cssVar("--r3")`），換主題才會跟著變。
- 字幕：
  - 跑 `prepare-composition.py` 後檢查 `<!-- CAPTIONS -->` 區塊：**拿掉「」引號**（引號會讓字幕斷成只有「主任」兩個字），太長擠成兩行的那則在 `timing/transcript.srt` 裡拆成兩則，再重跑 prepare。
- 檢查：`lint`（0 錯誤）→ `check --at ...`（對比要過，淺色狀態的字用 `--stepink` 0.8）→ `snapshot` 抽格做成一張總覽圖逐張看。

- 使用者有時會要求**影片提早結束**（第一支最後改成講完「家人不用一個人扛」就結束、不放自我介紹和 CTA）：刪掉後面的畫面、`<audio>` 的 `data-duration` 設在下一句開始前、`#captions` 用 `data-cut="<秒>"` 並把範本裡的 `END` 改成影片長度，最後一則字幕就會留到結束；再刪掉 `inputs/bgm.wav` 讓音樂依新長度重新產生（才有淡出）。

### ⑥ 1.3 倍＋背景輕音樂輸出

```bash
bash .claude/skills/tongxinyuan-reel/scripts/finish.sh projects/<名稱>      # 速度 1.3、音樂音量 0.11
```

- 會渲染原速 → 人聲加速並標準化音量（使用者錄音偏小聲）→ 混入背景音樂 → `output/<名稱>.mp4`。
- 背景音樂：`inputs/bgm.wav`。沒有的話自動用 `scripts/bgm.py` 原創合成（溫柔鋼琴分解和弦，無版權問題）。使用者有自己授權的音樂就放成這個檔名；想用 IG 內建音樂就做一版不加音樂的。
- **坑**：loudnorm 會吃掉最後約 3 秒聲音（第一支最後一句因此沒聲音）。`finish.sh` 已經先補靜音再處理；交付前一定要看 ffprobe：**影片和聲音長度要一樣**，並抽查最後一句的音量。
- 交付：`git add -f output/<名稱>.mp4`、commit、push，再用 SendUserFile 傳給使用者看。回報規格、修了什麼、提醒確認 `sources.md`（尤其收費表日期）。

### ⑦ 說明文字

使用者說 OK 後，照 reel-pipeline 步驟 ④（ig-caption Job A）寫，最後在 `brands/tongxinyuan/reel-log.md` 記一行（日期、影片名稱、開頭公式、第一句）。

## 使用者的偏好（累積）

- 配色：**森林綠**（`data-theme="forest"`）。深色底會覺得像黑色，不要用。
- 字型：**霞鶩文楷 TC**（影片、圖卡都用；範本已設定，標題與字幕加描邊）。
- 成品 **1.3 倍速＋背景輕音樂**。
- 字幕照腳本、頭尾空白剪掉。
- 自我介紹那句不出名牌，放總結圖。
- 不攻擊其他單位；不推銷感；長輩只放有簽肖像同意書的。
- 腳本口吻：專業但不嚴肅，句尾可以有「唷」這類語助詞。

使用者之後提出新的固定要求，就更新這一節和 `brands/tongxinyuan/brand.md`，並 commit。
