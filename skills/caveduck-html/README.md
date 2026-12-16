# 鴨答 HTML（caveduck-html）

![三支手機畫面：夜間郵務士聞雁書的介紹頁、潮間帶標本師殷照微的介紹頁、頂樓鐘錶匠柯望春的介紹頁](docs/hero.webp)

給 Claude 用的 skill。請 Claude 寫要貼進鴨答（Caveduck）角色頁「使用者說明（介紹）」欄位的 HTML 時，它會照實際貼進去測出來的規則寫：樣式全部寫在標籤上，只用鴨答留得住的那十種標籤，寫完再用附的腳本檢查一遍。

圖中的角色都是測試用的虛構範例，三頁都只用標籤上的 style，跑過檢查腳本沒有錯誤。

## 什麼時候用

- 把角色介紹、設定或故事做成能貼進介紹欄的 HTML。
- 把現成的網頁、海報或卿卿我我的角色頁搬進鴨答。原本寫在 `<style>` 的樣式、清單、表格和收合，會改寫成鴨答留得住的寫法。
- 貼進去後跑版：樣式整個不見、只剩純文字、畫面上多出一串黏成一行的字、後半段的內容整段消失。

## 安裝

**Claude Code**：把 `caveduck-html` 整個資料夾放進 `~/.claude/skills/`（Windows 是 `C:\Users\使用者名稱\.claude\skills\`）。重開 Claude Code 後，提到鴨答的 HTML 就會自動套用，也可以輸入 `/caveduck-html` 直接叫用。

**Claude 網頁版、桌面 App**：下載打包好的 [caveduck-html.skill](../caveduck-html.skill)，到 Claude 設定裡管理 Skills 的地方上傳。如果上傳畫面只接受 .zip，把副檔名改成 .zip 再上傳。

## 怎麼用

不用特別下指令，用平常的話說需求就好，例如：

- 「幫我把這份角色設定做成鴨答的介紹欄。」
- 「這段 HTML 貼進鴨答之後樣式整個不見，幫我看哪裡有問題。」
- 「把這張卿卿我我的角色頁搬到鴨答。」
- 「介紹欄中間多出一串黏在一起的字。」

Claude 會整理素材、把樣式全部寫在標籤上、清單和表格改用 Markdown，跑完檢查腳本再用手機寬度預覽。用到 skill 裡還沒測過的寫法時，它會先做一張測試卡，請你貼進介紹欄確認。

## 五條主要規則

1. 整份最多 15,000 字元，標籤、inline 樣式、內嵌圖片的 base64 都算在內。
2. 不能用 `<style>` 區塊。整段會被拿掉，所有 class 跟著失效，畫面變成沒有樣式的純文字。樣式一律寫在標籤的 `style` 屬性上。
3. 沒有 `<style>` 就沒有選擇器：`@media`、`:hover`、`@keyframes`、`::before`、`::after` 全部做不到，動畫只能靠會動的圖（data: 的 GIF、WebP，或內含 CSS 動畫的 SVG）。窄螢幕版面靠 `flex-wrap`、百分比寬度和 `max-width`，不能靠斷點切換。CSS 屬性本身沒有限制，`transform`、`position`、`grid`、`filter`、`writing-mode`、`aspect-ratio` 實測都能用。
4. **只有十種標籤能用**：`<div>`、`<span>`、`<br>`、`<p>`、`<h1>`～`<h6>`、`<strong>`、`<em>`、`<hr>`、`<a>`、`<img>`。其他測過的全部被拿掉，而且**裡面的文字會留下來黏成一行**，所以用錯標籤不是沒效果，是畫面上會多出一串亂掉的字。
5. 只貼內容片段，從外層 `<div>` 開始，不要 `<!doctype>` 和 `<html>`。圖片只能用完整的 `https://` 網址，鴨答沒有地方放檔案。

**標籤不夠用的地方交給 Markdown。** 鴨答會處理 Markdown，寫在有樣式的 `<div>` 裡面也一樣有效：列表、編號列表、表格、程式碼區塊、標題、分隔線、連結、圖片、粗體斜體刪除線都可用，只有 `>` 引用不行。版面用 `<div>` 加 inline style 排，條列和表格交給 Markdown，比自己用 `<div>` 刻省很多字數。

完整的支援狀況見 [references/support.md](references/support.md)。

## 修好前後

![左邊是標籤被拿掉後的畫面，人物檔案和條列都黏成一整段；右邊是改寫後的版本，表格、編號和引用都回來了](docs/before-after.webp)

左邊是模擬貼進鴨答後的畫面：這份檔案照平常的網頁寫法，樣式放在 `<style>` 裡、用 class 套用，人物檔案用 `<table>`，規矩用 `<ol>`，最後一段用 `<details>` 收合。`<style>` 整段被拿掉，只剩純文字；`<table>` 和 `<ol>` 也被拿掉，**儲存格和條列的文字黏成一整段**，「身高178 公分班別晚上十點到清晨五點」就是這樣來的；`<details>` 被拿掉，收不起來。右邊是照規則改寫後的版本：樣式寫在每個標籤的 `style` 上，表格用 `<div>` 排成兩欄，條列自己加編號，收合改成分區小標。

## 檢查腳本

![檢查腳本的輸出：broken.html 有 6 個錯誤，fixed.html 沒有錯誤](docs/checker.webp)

```
python scripts/check_html.py 檔案.html
```

只用 Python 標準函式庫，不必另外安裝套件，檔名可以用 `*`。它會算字數，列出 style 屬性和 data: 內嵌各佔多少，再把問題分成三種：

- 錯誤：一定要改，例如 `<style>`、`class` 屬性、十種以外的標籤、`<script>`、事件屬性、相對路徑、超過 15,000 字元。每一條都附上會怎麼壞掉，還有改用什麼寫法。
- 警告：確認過再決定，例如 `id` 屬性、`<!doctype>` 和整份骨架、`http://` 資源、字數超過 13,500，還有 support.md 裡標成「未測」的寫法。
- 參考：2,000 字元以上的 data: 內嵌，方便找出最佔字數的地方。

有錯誤時結束代碼是 1，沒有錯誤是 0。測試卡裡故意放了會被擋的寫法，拿測試卡跑一定會報錯，那是預期中的。

## 資料夾內容

| 檔案 | 內容 |
|---|---|
| `SKILL.md` | Claude 讀的主要說明：規則、工作流程、檔案骨架 |
| `references/support.md` | 支援狀況總表，每種寫法標成可用、不能用或未測，附實測紀錄 |
| `references/test-card.md` | 每張測試卡測了什麼、結果怎麼看、做新卡的規則 |
| `references/test-card-*.html` | 測試卡本身，貼進介紹欄就能一次看出哪些寫法有效 |
| `scripts/check_html.py` | 檢查腳本 |
| `README.md`、`docs/` | 給人看的說明和配圖，skill 本身用不到 |

## 注意

- 支援狀況是 2026 年在鴨答角色頁的介紹欄測出來的，鴨答改版後結果可能不同。創作者頁的自我介紹也吃 HTML，2026 年 12 月用 iPhone 測過，差別寫在 `references/support.md`。
- 官方文件只寫「支援 Markdown 和有限的 HTML，不是所有標籤都支援」，沒有公布白名單，細節都是靠實測補的。
- 標成「未測」的寫法，例如 `<b>`、`<i>`、`<u>`、`<small>`、`<img srcset>`、`word-break`、`position:fixed`，要用之前先做測試卡貼進介紹欄確認。
- `<img>` 的 `width`、`height` 屬性在圖片載不到時會照樣佔位。網址還沒上線就先貼，畫面上會出現一個大空框，後面的內容會被擠到捲軸下面，看起來像整段消失。
- 鴨答會在外部連結後面自己加一個紅色的「可以點開」標示，那不是你寫的。
- 卿卿我我、鴨答、MYMI 三邊的規則不同，同一份 HTML 不能互貼。卿卿我我請用 [loveydovey-html](../loveydovey-html)，MYMI 請用 [mymi-html](../mymi-html)。

## 回報問題、提出修改

發現規則有錯、有新的鴨答測試結果，或想提出修改，可以用下面兩種方式：

- **GitHub Issues**：[開一則新的 issue](https://github.com/kimmchii-app/kimmchii-app.github.io/issues/new?title=%5Bcaveduck-html%5D%20&body=%E6%83%B3%E5%9B%9E%E5%A0%B1%E7%9A%84%E6%98%AF%EF%BC%9A%EF%BC%88%E9%8C%AF%E8%AA%A4%E3%80%81%E6%96%B0%E7%9A%84%E6%B8%AC%E8%A9%A6%E7%B5%90%E6%9E%9C%E6%88%96%E4%BF%AE%E6%94%B9%E5%BB%BA%E8%AD%B0%EF%BC%89%0A%0A%E7%94%A8%E5%88%B0%E7%9A%84%E5%AF%AB%E6%B3%95%EF%BC%9A%0A%E5%9C%A8%E9%B4%A8%E7%AD%94%E7%9A%84%E4%BB%8B%E7%B4%B9%E6%AC%84%E7%9C%8B%E5%88%B0%E7%9A%84%E7%B5%90%E6%9E%9C%EF%BC%9A%0A%E4%BD%BF%E7%94%A8%E7%9A%84%E8%A3%9D%E7%BD%AE%E5%92%8C%E7%80%8F%E8%A6%BD%E5%99%A8%EF%BC%9A%0A)，標題會自動加上 `[caveduck-html]`。需要 GitHub 帳號。
- **私訊**：Threads [@kimmchii.obg](https://www.threads.com/@kimmchii.obg)。

回報鴨答測試結果時，請附上用到的寫法、在介紹欄看到的結果，以及使用的裝置和瀏覽器。
