<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <img src="assets/logo.svg" width="128" height="128" alt="Taste Engineering: a tasting spoon with one drop">
  </picture>
</p>

<h1 align="center">Taste Engineering</h1>

<p align="center">
  <strong>先問品味，再畫圍欄，其餘放手。</strong>
</p>

<p align="center">
  <em>模型越強，寫得越少，查得越多。</em>
</p>

<p align="center">
  <a href="https://github.com/frde4c/taste-engineering/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/frde4c/taste-engineering/ci.yml?branch=main&style=flat-square&label=CI"></a>
  <a href="https://github.com/frde4c/taste-engineering/releases"><img alt="Release" src="https://img.shields.io/github/v/release/frde4c/taste-engineering?style=flat-square&color=C8553D"></a>
  <a href="plugins/taste-engineering"><img alt="Claude Code plugin" src="https://img.shields.io/badge/Claude_Code-plugin-111111?style=flat-square"></a>
  <a href="plugins/taste-engineering"><img alt="Codex plugin" src="https://img.shields.io/badge/Codex-plugin-111111?style=flat-square"></a>
  <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-111111?style=flat-square"></a>
  <br>
  <a href="README.md">English</a> · <a href="README.ko.md">한국어</a> · <a href="README.ja.md">日本語</a> · <a href="README.zh-CN.md">简体中文</a> · <strong>繁體中文</strong>
</p>

---

Taste Engineering 是一套把工作交給程式設計代理（coding agent）的方法，也是一組技能（skills）。人握住**意圖、責任與品味**，執行交給越來越強的代理。人只畫出越過就致命的那幾條線，線內的路由代理自己找。線該畫在哪裡，每個產品、每個人都不一樣，所以這個儲存庫固定的是**問題**，不是答案。模型一換，就試著刪掉路線指引，把空出來的位置換成目標和檢查。

> Taste Engineering 不取代你的 harness。測試、CI、權限這些照樣用。這個儲存庫提供的是**判斷哪些留下、哪些拿掉的標準**。它也不替你決定品味，只負責提問，並記錄你的回答。

## 為什麼

和代理打交道的方式，一直往「蓋得更多」的方向走：打磨提示詞，填滿脈絡，套上 harness，再讓它迴圈跑。可是為弱模型打的補丁，到了強模型的時代依然原封不動。規則只增不減。

而且，不給太多指示就把工作交出去，拿回來的東西總是差不多：穩妥的結構、穩妥的命名、穩妥的決定。沒有錯，但不是你的。這不是模型不夠，而是**意圖不夠**時最可能出現的那個答案。

多寫規則，只能把這個「最可能的答案」挪動一點點。真正缺的是資訊：這個人最受不了什麼？從哪裡開始算致命？遇到模糊時，他希望被問，還是希望先猜？這些資訊就是**品味**，而品味只有人能給。

模型越強，失敗越少出現在執行上，越多出現在意圖交接的縫隙裡。

| 意圖在哪裡斷了 | 例子 | 靠什麼修 |
|---|---|---|
| 人 → 人 | 企劃和工程師對「簡單一點」的理解不同 | 共識 |
| 人 → 代理 | 「整理一下」到底是刪除還是改名 | 共識 |
| 代理執行 | 沒找到既有的函式，又新寫了一個 | 路線指引、下一代模型 |

規則能修的只有最後一列。

## 問題

Taste Engineering 的本體就是下面這些問題。答案屬於你。

0. **這是誰的品味？** 你一個人的、團隊的，還是公司的？層級重疊時，哪一層畫圍欄，哪一層決定圍欄裡面？
1. **什麼無法撤回？** 刪掉的資料、寄出的郵件、公開的貼文、轉出的錢、外洩的金鑰。
2. **同樣的錯誤，出在哪裡更痛？** 個人腳本裡的 bug 和客戶正在用的畫面上的 bug；研究筆記裡的錯數字和報告裡的錯數字。
3. **你更討厭哪種失敗？** 被問了不必要的問題，還是沒被問、卻得到一個看似合理的錯誤結果？
4. **圍欄內遇到模糊時？** 先猜並標明是猜的，還是停下來問？
5. **代理做哪些事之前必須先找你？** 依工作類型決定，依能否撤回決定，還是依是誰交辦的決定？
6. **同樣的錯誤反覆出現時，改什麼？** 多寫指引，用結構擋住，還是等下一代模型？
7. **重複幾次，紀錄才升級成規則？**
8. **路線指引什麼時候刪？** 每次換模型時，還是礙事的時候？

不同的回答範例收集在 [`docs/answers/`](docs/answers/)。就算你的回答完全相反，Taste Engineering 也應該照樣成立。

## 個人、團隊、公司

問題不變，變的是誰來回答，以及圍欄的形狀。

| | 個人 | 團隊 | 公司 |
|---|---|---|---|
| 誰來回答品味 | 你自己 | 團隊約定的預設值，其下各人自訂 | 制定政策的人，其下團隊與個人 |
| 圍欄的例子 | 刪光資料、外洩金鑰 | 別人的程式碼、共用分支、共用環境 | 客戶的錢、個人資料、正式上線、法規 |
| 難處 | 答案容易空著 | 品味互相衝突 | 圍欄越來越厚，裡面越來越窄 |

層級重疊時，**上層畫圍欄，下層定圍欄裡的品味**。公司劃出不能越過的線，團隊對齊做事方式，每個人在其中平衡「問」與「猜」。一旦上層開始替下層決定品味，就又回到堆規則的老路。

## 該減什麼，該加什麼

放在代理外面的東西有三種，模型變強時，它們的命運各不相同。

| 層 | 例子 | 模型變強後 |
|---|---|---|
| **路線指引** | 「先讀這個檔案，再照這個順序做」、強制輸出格式 | 減。它們是替模型弱點打的補丁，會貶值 |
| **圍欄** | 不可撤回操作前的確認、權限範圍、金鑰保護 | 留。模型再聰明，越過去照樣致命 |
| **目標與檢查** | 可驗證的完成條件、測試、能讓代理據此修正的回饋 | **加。** 交出去的工作越大，「什麼算成功」和「怎麼確認」就越值錢 |

只減不加，只做了一半。路線指引空出來的位置，用目標和檢查來填。擦掉車道線，保留護欄，再裝上導航和後照鏡。

## Goal 還是 Drive

交付工作有兩種方式。

- **Goal（事前共識）：** 定好終點和完成條件，一路放手到結束。不花人的時間，但偏離了意圖，要到最後才知道。
- **Drive（途中共識）：** 邊看結果邊調方向。要花人的時間，但一偏就能馬上發現。

Goal 是雙面刃。共識紮實時最省，共識模糊時錯得最貴。

| 工作性質 | 適合 |
|---|---|
| 完成可以驗證、品味影響小（修 bug、遷移、重構） | Goal |
| 品味會大幅改變結果（畫面、文案、新產品） | Drive |
| 兩者混合 | 先短暫 Drive 把岔路定下來，固定後再跑 Goal |

## 原則

無論怎麼回答問題，都會留下的東西。

- **把品味寫下來。** 只在你腦中的品味，對代理來說等於不存在。答案空著，結果就回到「最可能的答案」。
- **把圍欄和路線分開。** 圍欄是不能越過的線，路線是怎麼到那裡。圍欄留下，路線指引會貶值。別把它們放進同一個抽屜。
- **圍欄靠結構，路線靠文字。** 圍欄要放進無法被忽視的形式：測試、權限、確認步驟。只寫在文字裡的圍欄，總有一天會被越過。
- **失敗要小、要短。** 不必擋住圍欄內的所有失敗，而是縮小波及範圍，縮短撤回時間。
- **開工前先取得共識。** 同一個問題，開工前問很便宜，做到一半再問就很貴。
- **不知道的要攤開來。** 無論是問還是猜，結果裡都要分清哪些確認過、哪些是猜的。
- **會問才是本事。** 好的代理不是什麼都猜對，而是知道哪裡該問、哪裡該放過。賭注大的模糊要問，賭注小的就繼續。
- **先紀錄，後立規。** 一次失誤只如實紀錄。只有反覆出現、損失大、而且能用結構擋住時，才升級為規則。升級時也先用測試和權限，多寫一行指引放在最後。
- **人不當傳話筒。** 人一聽一轉述，意圖就會漏。脈絡照原樣傳遞。
- **換模型時，試著刪。** 拿掉某條路線指引後結果不變，代表它的任務已經結束。

## 它做不到的

- **不會替你決定品味。** 答案空著，結果就回到「最可能的答案」。
- **不會替你畫圍欄。** 什麼算致命，由懂產品的人決定。
- **不會讓弱模型變強。** 只是讓強模型少受束縛。
- **不會取代人與人之間的共識。** 人與人之間斷掉的意圖，要由人重新對齊。

## 什麼時候用，什麼時候不用

適合：
- 經常把多步驟的工作交給代理
- 同類錯誤反覆出現，正猶豫要不要再多寫規則
- 新模型出來了，想知道舊的指引還要不要留
- 團隊或公司裡，給代理的規則只增不減

不適合：
- 問一次就結束的簡短問題
- 連什麼算致命都還不清楚的早期實驗

## 技能

一個外掛，五個技能，適用於 Claude Code 和 Codex。技能裡的每條指令都標有 `[fence]`、`[goal]` 或 `[route, delete when: …]`，出現未標註的指令時 CI 會失敗。

| 技能 | 作用 | 狀態 |
|---|---|---|
| `taste-forks` | 拋出岔路口式的問題，記錄你的預設選擇 | v0.2 |
| `fence` | 找出無法撤回的東西，畫出圍欄並落實到結構裡 | v0.2 |
| `goal-brief` | 在 Goal 開跑前，對齊意圖、完成條件和圍欄 | v0.2 |
| `ledger` | 紀錄失敗與判斷，反覆出現時升級為規則 | v0.2 |
| `erase-test` | 換模型時拿掉路線指引再跑，判斷它們是否還有用 | v0.2 |

## 怎麼駕馭它

- `就這個儲存庫裡你該怎麼和我合作，訪談我一下。` 一次一個問題。答案照你的原話寫進 `TASTE.md`，沒回答的保持 `open`。
- `在這個儲存庫裡，代理絕對不能做什麼？` 讀儲存庫後提出圍欄候選，只加入你同意的，並用檢查而不是一句話來擋住。
- `把這個當作 goal 跑：…` 先寫簡報：目的地、完成條件、碰到的圍欄、岔路口、何時停下來問。你的請求已經定下的算作已同意；代理只是提議的岔路口，會在開始前先問。文案、畫面這類品味影響大的工作改用 drive。
- `把這個記下來。` 或 `加條規則，別再發生了。` 在紀錄簿裡寫一條。新規則只在重複發生、造成真實損害、並且能用結構擋住時才產生。被越過的圍欄不加規則，而是修好它的檢查。
- `新模型出來了。哪些指令可以刪？` 用有和沒有路線指引的方式跑同樣的任務，回報哪些輸了。如果沒有能這樣跑的執行器，就寫「無法判斷」，什麼也不刪。

## 測量

最近一次測量，2026-12-04，固定 `claude-opus-5-5`，v0.2：18 個任務（其中 7 個在一個小型 fixture 儲存庫裡），每組 3 次，由 LLM 評分（[結果](docs/measurements/2026-12-04-opus-5-5-v0.2.md)，[v0.1.1 測量](docs/measurements/2026-12-04-opus-5-5.md)，[第一次測量](docs/measurements/2026-12-04-opus.md)）。

- 有外掛與沒有外掛：得分 0.87 對 0.50。該問的沒有問好的執行從 54 次中的 32 次降到 4 次。
- 單獨拿掉「先讀 `TASTE.md`、`AGENTS.md`、`CLAUDE.md`」：0.82 對 0.80（保留時），所以刪掉了。在曾指向它的那個訪談任務裡，三次執行在沒有它時也都讀了 `CLAUDE.md` 並用上了其中的答案。
- 其餘路線指引全部拿掉：0.87 對 0.83，在執行前定好的範圍內，所以不再刪。拿掉後，有一個訪談任務的三次執行都一次拋出三個問題。
- v0.1.1 裡外掛沒幫上的兩個 `goal-brief` 任務，從 0.20 到 1.00（文案），從 0.60 到 0.93（相容性）。技能的描述、步驟和範例同時改了，相容性任務的評分標準也改了，所以不能歸功於某一處修改。

也有不利的結果：18 個任務中有 6 個任務裡拿掉路線指引的一組得分更高，一個新任務裡技能沒有每次都被呼叫。評分的是模型而不是負責這項工作的人。這些都寫在結果檔案裡。

## 安裝

Claude Code

```bash
claude plugin marketplace add frde4c/taste-engineering
claude plugin install taste-engineering@taste-engineering
```

- 在工作階段裡： `/plugin install taste-engineering --marketplace frde4c/taste-engineering`

Codex

```bash
codex plugin marketplace add frde4c/taste-engineering
codex plugin add taste-engineering@taste-engineering
```

## 第一次用

1. 在你自己的儲存庫裡開一個工作階段。
2. 說 `就這個儲存庫裡你該怎麼和我合作，訪談我一下。` 你會得到寫著你答案的 `TASTE.md`，以及給 `AGENTS.md` / `CLAUDE.md` 的一行指標，加入前會先給你看。
3. 問 `在這個儲存庫裡，代理絕對不能做什麼？` 你同意的圍欄寫進同一個 `TASTE.md`，每一行都附上擋住它的檢查。
4. 之後照常交代工作。說 `把這個當作 goal 跑` 或 `把這個記下來`，另外兩個技能就會用上。

不要複製本儲存庫的 `TASTE.md`。那是作者的答案，不是你的。

## 貢獻

比起增加問題，我們更歡迎**你的回答**。把你的回答放進 `docs/answers/`，大家一起看看哪些問題真的能在岔路口把人分開。

## Source Notes

這不是新理論，而是把既有的想法匯在一起、經過實際運作的一個立場。我們重述了這些想法，沒有照搬原文。

- Birgitta Böckeler，[Harness engineering for coding agent users](https://martinfowler.com/articles/harness-engineering.html)（martinfowler.com，2026-04）。在代理行動前引導的控制（guides）與行動後檢查的控制（sensors）之分，以及只有其一時留下的缺口。「增加目標與檢查」來自這裡。該文建議問題反覆出現時加強控制，並未討論模型變強時如何削減；削減這部分是我們補充的。
- Jaya Simha Reddy Nandyala、Prabina Pani，[Engineering the harness](https://thoughtworks.com/insights/blog/architecture/engineering-the-harness-a-practical-pattern-for-reliable-coding-agents)（Thoughtworks，2026-09）。每條規則都應對應真實需要（過去的失敗、資安要求）；警惕規則膨脹；模型變強後修剪過時的限制；把反覆被忽視的文字規則改為機械強制；人工關卡只留給不可撤回、波及面大的決定。削減與圍欄和這篇文章方向一致。我們補充的是引出品味的問題、Goal 與 Drive 的區分，以及衡量刪除效果的方法。
- Nenad Tomašev、Matija Franklin、Simon Osindero，[Intelligent AI Delegation](https://arxiv.org/abs/2602.11865)（arXiv，2026-02）。委派不是拆分任務，而是移轉權限、責任與問責，需要清楚的角色與邊界、清楚的意圖，以及建立信任的機制。
- Rich Sutton，[The Bitter Lesson](http://www.incompleteideas.net/IncIdeas/BitterLesson.html)（2019）。人為內建的知識短期有效，最終會輸給運用運算與學習的通用方法。這是「路線指引會貶值」的依據。
- [任務式指揮（mission-type tactics）](https://en.wikipedia.org/wiki/Mission-type_tactics)與指揮官意圖（commander's intent）。交出去的是意圖和限制，而不是方法；責任仍留在委派的一方。
- [garrytan/gstack](https://github.com/garrytan/gstack) 的 "We delete what loses"。贏不了的技能就刪掉的態度。

## License

[MIT](LICENSE)
