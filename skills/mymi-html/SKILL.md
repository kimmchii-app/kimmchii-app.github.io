---
name: mymi-html
description: 把角色介紹、宣傳海報或任何網頁版面，做成 MYMI（마이미、mymi.live）作品介紹頁「詳細說明」欄位可以直接貼上的 HTML 片段。內容來自實測：MYMI 會把整個 style 區塊拿掉、只吃標籤上的 inline style，但標籤白名單很寬，清單、表格、blockquote、pre、ruby 都能直接寫，字數上限 100,000。使用者提到 MYMI 的 HTML、詳細說明欄、作品介紹頁，要把海報或角色頁搬進 MYMI，或是貼進去後樣式整個消失、版面變純文字、收合打不開時，都要用這個 skill；就算沒講出平台名稱，只要是要貼進這個平台的 HTML 也一樣。不要用在卿卿我我（LoveyDovey，skill 是 loveydovey-html）或鴨答（Caveduck，skill 是 caveduck-html），三邊規則不同、不能互貼。
---

# MYMI HTML

MYMI 作品介紹頁的本文叫**詳細說明**。專家模式在「基本資訊」分頁，簡易模式在「選填」步驟，兩邊都是同一個欄位。寫在這裡的文字不會傳給 AI，純粹給讀者看。

官方只說「可以混用一般文字、Markdown、HTML」和「安全不佳的程式碼會被過濾」，沒有公布標籤白名單，所以這份 skill 整理的是實際貼進去測出來的結果。還沒測到的寫法都標成「未測」，不要當成可用。

創作者頁（個人檔案）的自我介紹也吃 HTML，但**上限只有 10,000 字元**，`min-width` 沒有作用，`<img>` 的 `height:100%` 也會失效。替代寫法和省字數的做法在 [references/support.md](references/support.md) 的「創作者頁」一節。

## 最重要的六條

1. **整份最多 100,000 字元**：標籤、inline 樣式、內嵌圖片的 base64 全部算在內，以字元數計算。這個額度很寬，正常的角色頁用不到一半。
2. **不能用 `<style>` 區塊**：包在 `<div>` 裡、放在 `<head>` 裡、放在整份的第一行，三個位置都測過，整段都會被拿掉。樣式一律寫在標籤的 `style` 屬性上。
3. **沒有 `<style>`，就沒有選擇器**：`@media`、`:hover`、`@keyframes`、`::before`、`::after`、CSS 變數、Google Fonts 全部做不到（動畫可以改用會動的背景圖，見 [references/patterns.md](references/patterns.md) 第 12 節）。版面要靠 `flex-wrap`、百分比寬度和 `max-width` 自己在窄螢幕成立，字型只能用裝置內建的。但 **CSS 屬性本身沒有限制**，`transform`、`position`、`grid`、`filter`、`backdrop-filter`、`writing-mode`、`aspect-ratio`、`100vh` 實測都能用。
4. **沒有任何互動**：`<details>`、`<input>`、`<button>`、頁內錨點全部被擋，所以沒有收合、沒有分頁、沒有點擊切換。**詳細說明就是一張一次攤開的靜態長頁**，內容要靠分區、標題和留白撐住。
5. **標籤白名單很寬**：清單、表格、`<blockquote>`、`<pre>`、`<ruby>`、`<figure>` 都能直接寫，不用像鴨答那樣自己用 `<div>` 刻。用錯標籤的症狀跟鴨答一樣——標籤被拿掉，**裡面的文字會留下來黏成一段**，所以畫面上會多出一串亂掉的字。
6. **寬度要自己收好**：詳細說明不是獨立的隔離區。`position:fixed` 黏的是整個螢幕，超寬元素會讓整個介紹頁左右拉。寬內容一定要自己包一層 `overflow-x:auto`。

**只貼內容片段**：`<!doctype>`、`<html>`、`<head>`、`<body>` 不會害整份被擋，但也不會解鎖任何東西，貼一個外層 `<div>` 就好。圖片只能用完整的 `https://` 網址，相對路徑和 `{{URL}}` 素材路徑都不行。

原始碼的換行和縮排**不會**變成 `<br>`，空行也不會把 HTML 切成兩半，所以 HTML 可以照平常排版。

## 工作流程

1. **整理素材**：要放的文字、圖片網址、配色。圖片要先放上網路（https），而且要確認網址真的通得了——破圖最常見的原因是檔案還沒推上線，不是被擋掉。素材分頁的圖片刪掉之後，介紹頁上那張圖就會失效，官方有特別提醒。
2. **寫 HTML**：照「檔案骨架」寫，樣式全部寫在 `style` 屬性上。
3. **跑檢查腳本**：`python scripts/check_html.py 檔案.html`。會算字數，也會抓出已知會被擋掉的寫法。
4. **在瀏覽器預覽**：把視窗調到 320、390、760 寬各看一次，確認沒有橫向捲動、照片比例正確、短句結尾沒有落單的一兩個字。
5. **貼進 MYMI 用預覽確認**：詳細說明欄位下方有預覽按鈕，不用發布就看得到。用到標成「未測」的寫法時，先做一張測試卡確認，做法見 [references/test-cards.md](references/test-cards.md)。

## 檔案骨架

```html
<div style="max-width:560px;margin:0 auto;font-family:'PingFang TC','Noto Sans TC','Microsoft JhengHei',sans-serif;color:#ece7f3;line-height:1.8;background:#120f17;border-radius:18px;border:1px solid #2a2338;overflow:hidden;">
<div style="padding:34px 22px;text-align:center;background:radial-gradient(circle at 50% 25%,rgba(154,122,226,0.32) 0%,rgba(18,15,23,0) 62%),#120f17;border-bottom:1px solid #2a2338;">
<div style="font-size:40px;font-weight:800;letter-spacing:8px;padding-left:8px;">標題</div>
</div>
<div style="padding:20px 22px 4px;">
<div style="font-size:17px;font-weight:800;color:#c9a24a;margin-bottom:12px;letter-spacing:2px;">小標</div>
<div style="font-size:14px;color:#a39db2;">內文</div>
</div>
</div>
```

- 外層一個 `<div>` 包住全部，設 `max-width` 和 `margin:0 auto`，在寬螢幕上才不會拉得太開。
- `overflow:hidden` 搭配 `border-radius`，子元素的背景色才不會蓋出圓角。
- 字距大的標題記得補 `padding-left`，抵銷最後一個字的字距，置中才會真的置中。
- 要用明體時，字型寫 `'Noto Serif TC','Songti TC','Hiragino Mincho ProN','PMingLiU',serif`。少了 `Hiragino Mincho ProN`，iPhone 會退成黑體。

## 支援狀況

完整清單和每項的備註在 [references/support.md](references/support.md)。寫之前先看一眼這張摘要：

| 類別 | 可以用 | 不能用 | 還沒測 |
|---|---|---|---|
| 標籤 | `<div>`、`<p>`、`<span>`、`<br>`、`<h1>`～`<h6>`、`<strong>`／`<em>`／`<b>`／`<i>`／`<u>`／`<s>`／`<del>`、`<mark>`／`<small>`／`<sub>`／`<sup>`／`<code>`、`<ul>`／`<ol>`／`<li>`、`<table>` 整組（含 `colspan`）、`<blockquote>`、`<pre>`、`<hr>`、`<figure>`／`<figcaption>`、`<ruby>`／`<rt>`、`<a>`、`<img>` | `<style>`、`<link>`、`<details>`／`<summary>`、`<input>`／`<button>`、`<form>`／`<textarea>`／`<select>`、`<progress>`／`<meter>`、inline SVG、`<picture>`／`<source>`、`<video>`／`<audio>`、`<iframe>`、`<script>` | — |
| 樣式 | 標籤上的 `style` 屬性，而且 **CSS 屬性目前沒發現任何限制**：漸層、`border-radius`、陰影、`flex`、`grid`、`position`（含 `fixed`、`sticky`）、`transform`、`opacity`、`filter`、`backdrop-filter`、`aspect-ratio`、`object-fit`、`writing-mode`、`overflow-x:auto`、`height:100vh` | class／id 選擇器、`@media`、`:hover`、`@keyframes`、`::before`／`::after`、CSS 變數、Google Fonts、`@font-face` | `word-break` |
| 圖片 | 完整 https 網址的 `<img>`（`alt` 會顯示）、CSS 背景圖用網址、**CSS 背景圖用 data:（含 data: SVG）**、**data: 的 GIF、動態 WebP、內含 CSS 動畫的 SVG 當背景圖都會動**、emoji | `<img>` 用 data:、相對路徑、`{{URL}}` 素材路徑、inline SVG、`<picture>`／`<source>` | `srcset`、網址版的動圖 |
| 文字 | 原始碼的換行和縮排（不會變 `<br>`）、區塊中間空一行、HTML 註解、全形空白、HTML 實體。沒有空格的長字串會自己折行，不會撐破版面 | — | 半形連續空白會壓成一個（跟一般 HTML 一樣） |
| Markdown | 可以跟 HTML 混寫，**寫在 HTML 裡面也有效，而且吃得到外層的樣式**，寫在所有 HTML 之後也有效 | — | — |
| 互動 | 外部連結（但在同一個分頁開），`<a>` 包住 `<img>` 也可以點 | JavaScript、`<details>` 收合、`<input>`、`<button>`、`#錨點`、`target="_blank"` | — |

## 沒有 `<style>`、沒有那些標籤，要怎麼寫

| 平常會做的事 | 在 MYMI 怎麼做 |
|---|---|
| 用 class 共用樣式 | 只能每個標籤重寫一次。樣式字串先在程式裡存成變數，產生 HTML 時套用，才不會抄錯 |
| `@media` 換窄螢幕版面 | `display:flex` 加 `flex-wrap:wrap`，子項用 `flex:1 1 240px`，寬度不夠就自己換行 |
| `:hover`、按鈕互動 | 做不到，一次把內容都攤開 |
| `<details>` 收合長段落 | 做不到，拆成幾個小區塊，用標題和留白分開 |
| `@keyframes` 閃爍、旋轉 | 寫進 SVG 自己的 `<style>`，編碼成 data: 當 CSS 背景圖（見 patterns.md 第 12 節） |
| `::before` 畫裝飾線 | 多放一個 `<div>` 或 `<span>` 當裝飾 |
| `<ul>`／`<ol>` 條列 | 直接寫，標籤可以用。想自己控制符號和樣式才用 `<div style="padding-left:16px;text-indent:-16px;">・項目</div>` |
| `<table>` 表格 | 直接寫，整組標籤都可以用，比自己用 `<div>` 排兩欄省字數 |
| inline SVG 圖示 | 編碼成 data: 寫進 CSS 背景圖（見 [references/patterns.md](references/patterns.md)），或用 emoji、圖片網址 |
| 自訂字型 | 做不到。字型堆疊只能接裝置內建的字型 |
| 影片、音檔、嵌入外站 | 做不到。放一張縮圖，再用 `<a>` 連出去 |

## 跟另外兩個平台的差別

同一份內容不能三邊互貼，寫之前先確認是哪一個平台。

| | 卿卿我我 | 鴨答 | MYMI |
|---|---|---|---|
| 字數上限 | 50,000 | 15,000 | 100,000 |
| `<style>` 區塊 | 可用 | 不能用 | 不能用 |
| 清單、表格 | 可用 | 不能用，要靠 Markdown | 可用 |
| 收合、分頁 | 可用 | 不能用 | 不能用 |
| 動畫 | 可用 | 只能靠會動的圖 | 只能靠會動的圖 |
| 自訂字型 | 可用 | 不能用 | 不能用 |
| Markdown | 未測 | 可用 | 可用 |
| data: 圖片 | 可用 | 可用 | 只有 CSS 背景圖可用 |

從鴨答搬過來最省事：寫法同一套，而且可以把自己刻的條列和兩欄表格換回 `<ul>` 和 `<table>`。從卿卿我我搬過來要拆掉收合、分頁和自訂字型，動畫改寫成會動的 SVG 背景圖，樣式全部從 `<style>` 搬到標籤上。

## 檢查腳本抓什麼

`python scripts/check_html.py 檔案.html`，檔名可以用 `*`。

- **錯誤**：超過 100,000 字元、`<style>`、`<link>`、`<script>`、事件屬性、`javascript:` 網址、`class` 屬性、相對路徑、已知會被拿掉的標籤、`<img>` 用 data:、`<img>` 的 `width`／`height` 屬性、`#` 錨點連結、`{{URL}}` 之類的巨集。
- **警告**：字數接近上限、`<!doctype>` 之類的文件標籤、`http://` 資源、`id` 屬性、`target="_blank"`、寫死的大寬度、`100vw`、超過 10,000 字元（創作者頁的上限）、`min-width` 和 `<img>` 的 `height:100%`（創作者頁會失效）、標成「未測」的寫法。
- **參考**：超過 2,000 字元的 data: 內嵌。

測試卡裡面故意包含會被擋的寫法，所以拿測試卡跑這支腳本一定會報錯，那是預期中的。
