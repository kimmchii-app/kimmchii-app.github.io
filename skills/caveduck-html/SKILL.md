---
name: caveduck-html
description: 把角色介紹、宣傳海報或任何網頁版面，做成「鴨答」（Caveduck）角色頁的「使用者說明（介紹）」欄位可以直接貼上的 HTML 片段。內容來自實測：鴨答會把整個 style 區塊拿掉、只吃標籤上的 inline style，字數上限 15,000。使用者提到鴨答的 HTML、Caveduck 的介紹欄、要把海報或角色頁搬進鴨答，或是貼進鴨答後樣式整個消失、版面變純文字、後面的內容被截掉時，都要用這個 skill；就算沒講出平台名稱，只要是要貼進這個平台的 HTML 也一樣。不要用在卿卿我我（LoveyDovey）的 HTML 功能，那是另一個 skill（loveydovey-html），兩邊規則不同、不能互貼。
---

# 鴨答 HTML

鴨答（Caveduck）角色頁的幾個欄位吃 Markdown 和一部分 HTML，最常拿來放宣傳版面的是「使用者說明（介紹）」——這個欄位不進 AI 學習，純粹給讀者看。

官方文件只寫「支援 Markdown 和有限的 HTML，不是所有標籤都支援」，沒有給白名單，所以這份 skill 整理的是實際貼進鴨答測出來的結果。還沒測到的寫法都標成「未測」，不要當成可用。

創作者頁（個人檔案）的自我介紹也吃 HTML，實測差別在 [references/support.md](references/support.md) 的「創作者頁」一節。

## 最重要的五條規則

1. **整份最多 15,000 字元**：標籤、inline 樣式、內嵌圖片的 base64 全部算在內，以字元數計算。
2. **不能用 `<style>` 區塊**：整段會被拿掉，所有 class 跟著失效，畫面變成沒有樣式的純文字。樣式一律寫在標籤的 `style` 屬性上。
3. **沒有 `<style>`，就沒有選擇器**：`@media`、`:hover`、`@keyframes`、`::before`、`::after` 全部做不到（動畫可以改用會動的圖，見「會動的圖」一節）。版面要靠 `flex-wrap`、百分比寬度和 `max-width` 自己在窄螢幕成立，不能靠斷點切換。但 **CSS 屬性本身沒有限制**：`transform`、`position`、`grid`、`filter`、`writing-mode`、`aspect-ratio` 實測都能用。
4. **只能用這十種標籤**：`<div>`、`<span>`、`<br>`、`<p>`、`<h1>`～`<h6>`、`<strong>`、`<em>`、`<hr>`、`<a>`、`<img>`。測過的其他標籤全部被拿掉——`<ul>`／`<ol>`／`<li>`、`<table>`、`<details>`、`<blockquote>`、`<code>`、`<pre>`、`<iframe>`、`<video>`、`<audio>`、`<input>`、`<button>`、`<picture>`、inline SVG。而且**裡面的文字會留下來黏成一行**，所以用錯標籤不是沒效果，是畫面上會多出一串亂掉的字。
5. **只貼內容片段**：`<!doctype>`、`<html>`、`<head>`、`<body>` 都不需要，貼一個外層 `<div>` 就好。圖片只能用完整的 `https://` 網址，鴨答沒有地方放檔案，相對路徑找不到。

原始碼的換行和縮排**不會**變成 `<br>`，所以 HTML 可以照平常排版，不用擠成一行。

**標籤不夠用的地方，用 Markdown 補。** 鴨答會處理 Markdown，而且在有樣式的 `<div>` 裡面也一樣有效：列表、編號列表、表格、程式碼區塊、標題、分隔線、連結、圖片、粗體斜體刪除線全部可用，只有 `>` 引用不行。所以版面用 `<div>` 加 inline style 排，條列和表格交給 Markdown，比自己用 `<div>` 刻省很多字數。

## 工作流程

1. **整理素材**：要放的文字、圖片網址、配色。圖片要先放上網路（https），而且要確認網址真的通得了——破圖最常見的原因是檔案還沒推上線，不是被鴨答擋掉。
2. **寫 HTML**：照「檔案骨架」寫，樣式全部寫在 `style` 屬性上。
3. **跑檢查腳本**：`python scripts/check_html.py 檔案.html`。會算字數，也會抓出已知會被擋掉的寫法，見本文最後一節。
4. **在瀏覽器預覽**：把視窗調到 320、390、760 寬各看一次，確認沒有橫向捲動、照片比例正確、短句結尾沒有落單的一兩個字。鴨答的介紹欄寬度不固定，讀者多半用手機看。
5. **請使用者貼進鴨答確認**：用到這份 skill 標成「未測」的寫法時，先做一張測試卡讓使用者貼進去試，做法見 [references/test-card.md](references/test-card.md)。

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
- 創作者頁的連結預設沒有底線，要在外層 `<div>` 寫 `text-decoration:underline`，讀者才看得出可以點。

## 支援狀況

完整清單和每項的備註在 [references/support.md](references/support.md)。寫之前先看一眼這張摘要：

| 類別 | 可以用 | 不能用 | 還沒測 |
|---|---|---|---|
| 標籤 | 只有這十種：`<div>`、`<span>`、`<br>`、`<p>`、`<h1>`～`<h6>`、`<strong>`、`<em>`、`<hr>`、`<a>`、`<img>` | 其餘測過的全部：`<style>`、`<ul>`／`<ol>`／`<li>`、`<table>`、`<details>`、`<blockquote>`、`<code>`、`<pre>`、`<iframe>`、`<video>`、`<audio>`、`<input>`、`<button>`、`<picture>`、inline SVG、`<script>` | `<b>`、`<i>`、`<u>`、`<small>` |
| 樣式 | 標籤上的 `style` 屬性，而且 **CSS 屬性目前沒發現任何限制**：漸層、`border-radius`、陰影、`flex`、`grid`、`position`（含 `sticky`）、`transform`、`opacity`、`filter`、`backdrop-filter`、`aspect-ratio`、`object-fit`、`writing-mode`、`overflow-x:auto` 都實測可用 | class 選擇器、`@media`、`:hover`、`@keyframes`、`::before`／`::after` | `position:fixed`、`word-break` |
| 圖片 | 完整 https 網址的 `<img>`（`alt` 會顯示）、CSS 背景圖用網址、data: 圖片（含 data: SVG）、**data: 的 GIF、動態 WebP、內含 CSS 動畫的 SVG 都會動**、emoji | 相對路徑、inline SVG、`<picture>`／`<source>` | `srcset`、網址版的動圖 |
| 文字 | 原始碼的換行和縮排（不會變 `<br>`）、全形空白、HTML 實體 | 半形連續空白（會被壓成一個） | `<b>`、`<i>`、`<u>`、`<small>` |
| Markdown | 列表、編號列表、表格、程式碼區塊、行內程式、`##` 標題、`---`、連結、圖片、`**粗體**`、`*斜體*`、`~~刪除線~~`。`<div>` 裡面和外面都有效，而且吃得到外層 `<div>` 的樣式 | `>` 引用 | 區塊語法前後不空一行會怎樣 |
| 互動 | 外部連結（鴨答會自動加紅色的「可以點開」標示） | JavaScript、`<details>` 收合、`<input>`、`<button>` | `#錨點` 會不會跳 |

**鴨答的介紹欄基本上是一張靜態海報**：沒有收合、沒有分頁、沒有點擊切換，內容只能一次全部攤開，版面要靠分區和留白撐住。

## 沒有 `<style>`、沒有那些標籤，要怎麼寫

| 平常會做的事 | 在鴨答怎麼做 |
|---|---|
| 用 class 共用樣式 | 只能每個標籤重寫一次。樣式字串先在程式裡存成變數，產生 HTML 時套用，才不會抄錯 |
| `@media` 換窄螢幕版面 | `display:flex` 加 `flex-wrap:wrap`，子項用 `flex:1 1 240px`，寬度不夠就自己換行 |
| `:hover`、按鈕互動 | 做不到，一次把內容都攤開 |
| `<details>` 收合長段落 | 做不到，拆成幾個小區塊，用標題和留白分開 |
| `@keyframes` 閃爍、旋轉 | 寫進 SVG 自己的 `<style>`，編碼成 data: 放進 `<img>`，見「會動的圖」 |
| `::before` 畫裝飾線 | 多放一個 `<div>` 或 `<span>` 當裝飾 |
| `<ul>`／`<ol>` 條列 | 用 Markdown 的 `- 項目`／`1. 項目`，前後空一行。想自己控制符號和樣式才用 `<div style="padding-left:16px;text-indent:-16px;">・項目</div>` |
| `<table>` 表格 | 用 Markdown 表格。配色一定要搭得上版面時，才改用 `display:flex` 兩欄：左欄 `flex:0 0 4.2em`、右欄 `flex:1`，一列一個 `<div>` |
| `<pre>`、`<code>` | 用 Markdown 的反引號區塊和行內反引號，縮排會保留 |
| `<blockquote>` 引用 | Markdown 的 `>` 也不行，只能自己刻：`<div style="padding-left:12px;border-left:3px solid …;">` |
| inline SVG 圖示 | 編碼成 data: 放進 `<img src>`，或用 emoji、圖片網址 |
| 影片、音檔、嵌入外站 | 做不到。放一張縮圖，再用 `<a>` 連出去 |
| CSS 變數換主題 | 顏色寫死。要換色時用程式重新產生整份 HTML |
| 排版要留空隙 | 用全形空白，半形連續空白會被壓成一個 |

## 會動的圖

頁面上不能寫 `@keyframes`，但圖片自己可以動。測試卡 05 實測，下面三種內嵌寫法在鴨答都會動：

- **SVG**：首選，向量、字數少。`@keyframes` 寫在 SVG 自己的 `<style>` 裡，整段編碼成 data: 放進 `<img src>`。鴨答拿掉的是頁面上的 `<style>`，管不到 SVG 檔裡面的。
- **GIF**、**動態 WebP**：點陣動畫用 base64 內嵌。96×32、9 格的小圖約 1,000～1,200 字元，圖一大就很吃字數。

```python
import urllib.parse

svg = ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 96 32'>"
       "<style>#d{animation:r 1s linear infinite}"
       "@keyframes r{to{transform:translateX(76px)}}</style>"
       "<rect id='d' x='6' y='12' width='8' height='8' fill='#c9a24a'/></svg>")
img = '<img src="data:image/svg+xml,%s" alt="" style="width:96px;height:auto;">' % urllib.parse.quote(svg, safe="")
```

- 整段都要編碼：`#` 沒編碼成 `%23` 的話，後面會被瀏覽器當成網址片段切掉，圖就壞了。改用 base64 也可以。
- 第一格要是完整的畫面。讀者的裝置不播動圖時只會看到第一格；SVG 則會停在沒套動畫的樣子。
- 網址版的動圖（`<img>` 或背景圖放 https 網址）還沒測過。

## 省字數

15,000 字元聽起來夠用，但 inline 樣式很吃字數：一份八個區塊、兩張照片、沒有 SVG 的角色介紹，實測 8,400 字元。超過上限時依序處理：

1. **能交給 Markdown 的就交出去。** 一行 `- 項目` 比一行 `<div style="padding-left:16px;text-indent:-16px;">・項目</div>` 省五十幾個字元，表格差更多。
2. 只留看得出差別的屬性，重複的 `box-shadow`、`letter-spacing` 能砍就砍。
3. 圖片一律用網址，不要用 data: 內嵌。
4. 刪掉縮排和換行。注意 Markdown 的區塊語法前後要留空行，那幾行不能刪。
5. 顏色用三碼（`#fff`）而不是六碼，`rgba()` 的小數點前面的 0 可以省（`.3` 不是 `0.3`）。
6. 還是超過就砍區塊，不要砍到字被截掉。

字數一律用字元數計算，例如 Python 的 `len(text)`。

## 跟卿卿我我的差別

兩邊的 HTML **不能互貼**：

| | 鴨答 | 卿卿我我 |
|---|---|---|
| 字數上限 | 15,000 | 50,000 |
| `<style>` 區塊 | 不能用 | 可用（內容不能有 `<`） |
| class 選擇器 | 不能用 | 可用 |
| `@media`、`@keyframes` | 不能用 | 可用 |
| `<details>` 收合 | 不能用 | 可用 |
| inline SVG | 不能用 | 可用 |
| `<ul>`、`<table>` | 不能用 | 可用 |
| 完整的 `<html>` 骨架 | 不需要，貼片段 | 貼完整檔案 |

同一個角色要上兩邊時，分成兩份檔案維護，不要想著共用。卿卿我我那邊用 [loveydovey-html](../loveydovey-html/SKILL.md) skill。

## 怎麼補新結果

鴨答沒有公開的標籤白名單，所以這份清單只能靠一張一張貼進去累積。做法在 [references/test-card.md](references/test-card.md)：那份檔案有一張現成的測試卡，請使用者貼進鴨答的介紹欄、截一張圖回來，照圖把 support.md 裡那幾列從「未測」改成「可用」或「不能用」，備註寫上實測時的寫法。

## 檢查腳本

`python scripts/check_html.py 檔案.html [更多檔案…]`，檔名可以用 `*`。

只用 Python 標準函式庫。先印出字數和 style 屬性、data: 內嵌各佔多少，再列出：

- **錯誤**（一定要改）：超過 15,000 字元、`<style>` 區塊、`class=`、實測會被拿掉的標籤（`<ul>`／`<ol>`／`<li>`、`<table>`、`<details>`／`<summary>`、inline SVG）、`<script>`、`on…=` 事件屬性、`javascript:` 網址、相對路徑的資源。
- **警告**（確認過再決定）：字數超過 13,500、有 `<!doctype>`／`<html>`／`<head>`／`<body>`（介紹欄只要內容片段）、`id=`、`http://` 資源，以及所有還沒測過的標籤和 CSS 屬性，每一項都會告訴你它在 support.md 裡還是「未測」。
- **參考**：2,000 字元以上的 data: 內嵌內容，方便找出最佔字數的地方。

有錯誤時結束代碼是 1，沒有錯誤是 0。
