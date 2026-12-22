# MYMI HTML（mymi-html）

![三支手機畫面：燈塔看守人的角色頁、雨夜當鋪的直排海報、夜班花店店員的角色頁](docs/hero.webp)

給 Claude 用的 skill。請 Claude 寫要貼進 MYMI（마이미、mymi.live）作品介紹頁「詳細說明」欄位的 HTML 時，它會照實際貼進去測出來的規則寫：樣式全部寫在標籤上，避開會被 MYMI 拿掉的標籤，寫完再用附的腳本檢查一遍。

圖中的角色都是測試用的虛構範例，三頁都只用 inline style，跑過檢查腳本沒有錯誤。

## 什麼時候用

- 把角色介紹、設定或故事做成能貼進詳細說明的 HTML。
- 把現成的網頁、海報或卿卿我我的角色頁搬進 MYMI。原本寫在 `<style>` 的樣式、收合和分頁，會改寫成 MYMI 留得住的寫法。
- 貼進去後跑版：樣式整個不見、只剩白色純文字、收合打不開、圖片破圖。

## 安裝

**Claude Code**：把 `mymi-html` 整個資料夾放進 `~/.claude/skills/`（Windows 是 `C:\Users\使用者名稱\.claude\skills\`）。重開 Claude Code 後，提到 MYMI 的 HTML 就會自動套用，也可以輸入 `/mymi-html` 直接叫用。

**Claude 網頁版、桌面 App**：下載打包好的 [mymi-html.skill](../mymi-html.skill)，到 Claude 設定裡管理 Skills 的地方上傳。如果上傳畫面只接受 .zip，把副檔名改成 .zip 再上傳。

## 怎麼用

不用特別下指令，用平常的話說需求就好，例如：

- 「幫我把這份角色設定做成 MYMI 的詳細說明。」
- 「這段 HTML 貼進 MYMI 之後只剩一堆白字，幫我看哪裡有問題。」
- 「把這張卿卿我我的角色頁搬到 MYMI。」
- 「預覽裡的圖片破圖了。」

Claude 會整理素材、把樣式全部寫在標籤上、跑檢查腳本，再用手機寬度預覽。用到 skill 裡還沒測過的寫法時，它會先做一張測試卡，請你貼進詳細說明的預覽確認。

## 六條主要規則

1. 整份最多 100,000 字元，標籤、inline 樣式、內嵌圖片的 base64 都算在內。
2. 不能用 `<style>` 區塊。包在 `<div>` 裡、放在 `<head>` 裡、放在整份的第一行，三個位置都測過，整段都會被拿掉。樣式一律寫在標籤的 `style` 屬性上。
3. 沒有 `<style>` 就沒有選擇器：`@media`、`:hover`、`@keyframes`、`::before`、CSS 變數、Google Fonts 都做不到，動畫只能靠會動的背景圖（data: 的 GIF、WebP，或內含 CSS 動畫的 SVG）。窄螢幕版面靠 `flex-wrap` 和百分比寬度，字型只能用裝置內建的。CSS 屬性本身目前沒發現限制。
4. 沒有任何互動：`<details>`、`<input>`、`<button>`、頁內錨點都會被擋，詳細說明是一張一次攤開的靜態長頁。
5. 標籤白名單很寬：清單、表格、`<blockquote>`、`<pre>`、`<ruby>`、`<figure>` 都能直接寫。用錯標籤時，標籤被拿掉，裡面的文字會黏成一段。
6. 寬度要自己收好：超寬的內容自己包一層 `overflow-x:auto`，不然整個介紹頁會左右拉。圖片只能用完整的 `https://` 網址，相對路徑和 `{{URL}}` 素材路徑都不行。

完整的支援狀況見 [references/support.md](references/support.md)。

## 修好前後

![左邊是樣式被拿掉的頁面，只剩白色純文字和一個藍色連結；右邊是改寫後的版本，有標題、人物檔案表格和分區小標](docs/before-after.webp)

左邊是模擬貼進 MYMI 後的畫面：這份檔案照平常的網頁寫法，樣式放在 `<style>` 裡、用 class 套用，兩個段落用 `<details>` 收合，最下面還有一個 `#top` 的回到頂端連結。`<style>` 整段被拿掉，只剩白色純文字；`<details>` 被拿掉，標題和內容全部攤開；回到頂端點了也沒反應。右邊是照規則改寫後的版本：樣式寫在每個標籤的 `style` 上，收合改成分區小標，回到頂端拿掉。

## 檢查腳本

![檢查腳本的輸出：broken.html 有 4 個錯誤、1 個警告，fixed.html 沒有錯誤](docs/checker.webp)

```
python scripts/check_html.py 檔案.html
```

只用 Python 標準函式庫，不必另外安裝套件，檔名可以用 `*`。它會算字數，列出 style 屬性和 data: 內嵌各佔多少，再把問題分成三種：

- 錯誤：一定要改，例如 `<style>`、`class` 屬性、`<details>`、`<button>`、inline SVG、`<img>` 用 data:、相對路徑、`#錨點` 連結、超過 100,000 字元。
- 警告：確認過再決定，例如 `id` 屬性、`target="_blank"`、寫死的大寬度、還沒測過的寫法。
- 參考：2,000 字元以上的 data: 內嵌，方便找出最佔字數的地方。

有錯誤時結束代碼是 1，沒有錯誤是 0。測試卡裡故意放了會被擋的寫法，拿測試卡跑一定會報錯，那是預期中的。

## 資料夾內容

| 檔案 | 內容 |
|---|---|
| `SKILL.md` | Claude 讀的主要說明：規則、工作流程、檔案骨架 |
| `references/support.md` | 支援狀況總表，每種寫法標成可用、不能用或未測 |
| `references/patterns.md` | 常用寫法的程式碼範例，包含 data: SVG 圖示、兩欄資料表、窄螢幕自動換行、從鴨答或卿卿我我搬過來 |
| `references/test-cards.md` | 每張測試卡測了什麼、結果怎麼看、做新卡的規則 |
| `references/測試卡-*.html` | 測試卡本身，貼進詳細說明的預覽就能一次看出哪些寫法有效 |
| `scripts/check_html.py` | 檢查腳本 |
| `README.md`、`docs/` | 給人看的說明和配圖，skill 本身用不到 |

## 注意

- 支援狀況是 2026 年 12 月在詳細說明欄位的預覽裡測出來的。發布後的頁面跟預覽有沒有差別，還沒確認；MYMI 改版後結果也可能不同。
- 創作者頁的自我介紹也吃 HTML，2026 年 12 月用 iPhone 測過。那裡的上限只有 10,000 字元，`min-width` 沒有作用，`<img>` 的 `height:100%` 也會失效，替代寫法和省字數的做法在 `references/support.md`。
- 官方只說可以混用一般文字、Markdown、HTML，以及不安全的程式碼會被過濾，沒有公布標籤白名單，細節都是靠實測補的。
- 標成「未測」的寫法，例如 `<img srcset>`、`word-break`，要用之前先做測試卡貼進預覽確認。
- 卿卿我我、鴨答、MYMI 三邊的規則不同，同一份 HTML 不能互貼。卿卿我我請用 [loveydovey-html](../loveydovey-html)。

## 回報問題、提出修改

發現規則有錯、有新的 MYMI 測試結果，或想提出修改，可以用下面兩種方式：

- **GitHub Issues**：[開一則新的 issue](https://github.com/kimmchii-app/kimmchii-app.github.io/issues/new?title=%5Bmymi-html%5D%20&body=%E6%83%B3%E5%9B%9E%E5%A0%B1%E7%9A%84%E6%98%AF%EF%BC%9A%EF%BC%88%E9%8C%AF%E8%AA%A4%E3%80%81%E6%96%B0%E7%9A%84%E6%B8%AC%E8%A9%A6%E7%B5%90%E6%9E%9C%E6%88%96%E4%BF%AE%E6%94%B9%E5%BB%BA%E8%AD%B0%EF%BC%89%0A%0A%E7%94%A8%E5%88%B0%E7%9A%84%E5%AF%AB%E6%B3%95%EF%BC%9A%0A%E5%9C%A8%20MYMI%20%E9%A0%90%E8%A6%BD%E8%A3%A1%E7%9C%8B%E5%88%B0%E7%9A%84%E7%B5%90%E6%9E%9C%EF%BC%9A%0A%E4%BD%BF%E7%94%A8%E7%9A%84%E8%A3%9D%E7%BD%AE%E5%92%8C%E7%80%8F%E8%A6%BD%E5%99%A8%EF%BC%9A%0A)，標題會自動加上 `[mymi-html]`。需要 GitHub 帳號。
- **私訊**：Threads [@kimmchii.obg](https://www.threads.com/@kimmchii.obg)。

回報 MYMI 測試結果時，請附上用到的寫法、在預覽裡看到的結果，以及使用的裝置和瀏覽器。
