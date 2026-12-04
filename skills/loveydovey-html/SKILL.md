---
name: loveydovey-html
description: 把角色介紹、宣傳海報或任何網頁版面，做成「卿卿我我」（LoveyDovey）App 的 HTML 功能可以直接貼上的單一 HTML 檔。內容來自實測：哪些 CSS、互動、字型、圖片寫法在 App 裡有效，哪些會被過濾掉，5 萬字上限怎麼省。使用者提到卿卿我我的 HTML、角色頁 HTML、要把海報或網頁搬進 App，或是貼進 App 後跑版、樣式整個消失、動畫不動、按鈕沒反應時，都要用這個 skill；就算沒講出 App 名稱，只要是要貼進這個 App 的 HTML 也一樣。
---

# 卿卿我我 HTML

卿卿我我 App 的角色可以放一段自訂 HTML。App 顯示前會先過濾內容。編輯頁的「可以用與不能用的」有一份簡短的官方清單（2026 年 12 月版，全文抄在 [references/support.md](references/support.md) 的「官方清單」），但只列了大類；這份 skill 另外整理實際貼進 App 測出來的結果。官方清單和實測結果原本不一致的地方，重測結果在下方「官方說法與實測」一節。

## 最重要的五條規則

1. **整份最多 50,000 字元**：標籤、樣式、內嵌圖片的 base64 全部算在內，以字元數計算，不是位元組。
2. **不能有 JavaScript**：`<script>` 和 `onclick` 這類屬性都會被拿掉。互動只能靠 `<details>`，或 `tabindex` 加 `:focus`。
3. **`<style>` 的內容不能出現 `<`**：連 CSS 註解裡的也算。只要出現 `<` 後面接英文字母或數字（例如註解寫了 `<style>`、`@property` 的 `syntax:"<angle>"`、`@media (width<600px)`），App 會把整個 `<style>` 拿掉，頁面直接變成沒有樣式的純文字，看起來就是嚴重跑版。實測 `<` 前後留空格（`width < 600px`）不會被拿掉，但最保險還是完全不用 `<`。
4. **外部資源一律用完整的 `https://` 網址**：相對路徑在 App 裡找不到檔案。字型只能從 Google Fonts 載入（用 `<style>` 裡的 `@import`），或用 data: 內嵌。其他網站的樣式表不要載入，官方列為會移除。
5. **先照手機寬度設計**：讀者幾乎都在手機上看，版面要在 320px 到 390px 寬時也排得好。

## 工作流程

1. **整理素材**：要放的文字、圖片網址、配色。圖片要先放上網路（https），App 裡不能上傳。如果是把現成的網頁搬過來，先列出原網頁用了哪些 JavaScript 互動，再照下方「互動」一節找替代做法。
2. **寫 HTML**：照「檔案骨架」寫，樣式集中在 `<style>`，用 class 共用。
3. **跑檢查腳本**：`python scripts/check_html.py 檔案.html`。它會算字數，也會抓出會被擋掉的寫法，見本文最後一節。
4. **在瀏覽器預覽**：把視窗調到 320、390、760 寬各看一次，確認沒有橫向捲動、照片比例正確、短句結尾沒有落單的一兩個字。
5. **請使用者貼進 App 確認**：用到這份 skill 沒列到的寫法時，先做一張測試卡讓使用者貼進去試，做法見 [references/patterns.md](references/patterns.md) 的「自我回報標籤」。

## 檔案骨架

```html
<!doctype html>
<html lang="zh-Hant-TW">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>頁面名稱</title>
</head>
<body style="margin:0;background:#15121c">
<div class="page">
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Serif+TC:wght@700&text=標題用到的字');
</style>
<style>
.page{max-width:720px;margin:0 auto;padding:40px 20px;box-sizing:border-box;background:#15121c;color:#eee;font:15px/1.9 "PingFang TC","Noto Sans TC","Microsoft JhengHei",sans-serif}
</style>
<!-- 內容 -->
</div>
</body>
</html>
```

- `<head>` 裡的 `<meta>`、`<title>` 只是為了在瀏覽器預覽時排版正確。官方清單說 `<meta>` 會被移除，貼進 App 後不會有作用，也不會造成錯誤；字數緊的時候可以整段刪掉。
- 字型用 `@import` 載入，單獨放一個 `<style>`：萬一 App 改變對 `@import` 的處理、把這段拿掉，也不會連累主要樣式。`<link>` 目前實測也有效，但官方列為會移除，之後可能失效，所以骨架不用它。
- `<style>` 放在 body 或 head 都有效。
- body 的背景色用 style 屬性再寫一次，樣式還沒套用前畫面才不會閃白。
- 外層容器限制 `max-width`，寬螢幕上才不會拉得太開。

## 官方說法與實測

官方清單和早期實測有三處不一致，2026-12-03 用 [references/conflict-test.html](references/conflict-test.html) 在編輯角色頁的預覽重測，結果如下：

| 寫法 | 官方清單 | 早期實測 | 2026-12-03 重測 | 建議 |
|---|---|---|---|---|
| `<link>` 載入 Google Fonts | 會被移除 | 有效 | 有效 | 能用，但官方說會移除，之後可能失效；首選 `@import` |
| `@import` 載入 Google Fonts | 「外部 CSS @import」會被移除，但「Google Fonts」列為可以用 | 有效 | 有效 | 首選。Google Fonts 是例外；單獨放一個 `<style>` |
| 單選按鈕、核取方塊做 CSS 分頁 | 可以用 | 點了沒反應 | 有效（`<label for>` 和 `<label>` 包住兩種都行，`<input>` 和 `for` 屬性都留著） | 可以用，寫法見 patterns.md 的「單選按鈕分頁」 |

早期實測說單選、核取方塊沒反應，可能是 App 之後改過版。App 再改版、某個寫法突然失效時，可以再貼一次 conflict-test.html 確認。

官方清單提到、這份 skill 原本沒列的標籤：`<meta>`、`<base>`、`<form>`、`<textarea>`、`<select>`、`<frame>`、`<object>`、`<embed>`、`<slot>`，都會被移除，不要用。

## 支援狀況

完整清單和每項的備註在 [references/support.md](references/support.md)。寫之前先看一眼這張摘要：

| 類別 | 可以用 | 不能用 |
|---|---|---|
| 樣式 | `<style>`（放在 body 或 head 都可以）、class、id、CSS 變數、`@media`、`@supports`、`@container`、`::before`／`::after`、`:has()`、`backdrop-filter`、`writing-mode` 直排、`position:sticky`、scroll-snap | `<style>` 內容有 `<` 接英文字母或數字（整段失效）、`@property`、`position:fixed`（不會固定，跟著內容捲動）、Google Fonts 以外的 `@import` |
| 動畫 | `@keyframes`、`transition`、用 class 讓 inline SVG 元素動、SVG 的 `<set>` 和 `<animateMotion>`、`animation-timeline:view()` 捲動淡入、data: 內嵌的 GIF 和動態 WebP | SVG 的 `<animate>`、`<animateTransform>`，包在 data: 背景圖裡也不會動 |
| 互動 | `<details>`／`<summary>`（加 `name` 可以一次只開一個）、`tabindex="0"` 加 `:focus`／`:focus-within`、`:active`、`::details-content` 展開動畫、外部連結（開新分頁）、單選按鈕和核取方塊（搭配 `<label>` 做 CSS 分頁、切換） | JavaScript、`onclick` 這類屬性、`<button>`、`<form>`、`<textarea>`、`<select>`、popover、`#錨點` 頁內連結、`<iframe>`、`<frame>` |
| 字型 | Google Fonts 的 `@import`（首選）、Google Fonts 的 `<link>`（實測有效，但官方列為會移除）、data: 內嵌的 woff2 | 指向其他網站的 `@font-face`（就算對方開了 CORS 也載不進來） |
| 圖片與影音 | 完整 https 網址的 `<img>` 和背景圖、data: 圖片、inline SVG、SVG 用 `url(#id)` 參照漸層／濾鏡／clipPath／mask、`<picture>`、`srcset` | SVG 的 `<use>`、`<video>`、`<audio>`、`<object>`、`<embed>` |
| 其他 | | `<meta>`、`<base>`、`<slot>`（官方列為會移除） |

## 互動：沒有 JavaScript 時怎麼做

原網頁的按鈕、分頁、點擊切換，改寫成下面幾種。程式碼範例都在 [references/patterns.md](references/patterns.md)。

- **展開收合**：`<details>` 加 `<summary>`。同一組加上相同的 `name` 屬性，打開一個時其他會自動收起，可以代替分頁切換。點開後的狀態會保留，適合放要讀的內容。想讓標題排成一列、像分頁鈕那樣，做法見 patterns.md 的「排成一列的分頁」（這個組合還沒在 App 裡測過）。
- **點一下顯示**：元素加 `tabindex="0"`，用 `:focus` 改它自己的樣式，用 `.外層:has(.按鈕:focus)` 控制頁面其他地方的內容，例如點平面圖上的房間，下方出現說明。點到別處會失去焦點、內容跟著收回，所以只適合「點了看一下」的效果；要停留的內容用 details。
- **按住回饋**：`:active` 加 `transition`。
- **左右滑動相簿**：`overflow-x:auto` 加 `scroll-snap-type:x mandatory`。
- **分頁、開關切換**：單選按鈕加 `<label>` 做分頁，核取方塊加 `<label>` 做開關，用 `:checked` 加 `~` 或 `:has()` 控制內容。跟 `<details name>` 比，標籤列可以自由排版，而且永遠有一頁打開。做法見 patterns.md 的「單選按鈕分頁」。

`<button>`、`<form>`、`<textarea>`、`<select>` 官方列為會移除，popover 點了沒反應，`#錨點` 連結和 iframe 也不能用。原網頁用這些做的效果，一律換成上面的寫法。

連到其他網站的 `<a href="https://…">` 可以用，點了會開新分頁。

## 動畫

- 用 `@keyframes` 加 class。inline SVG 裡的元素也能這樣動，記得加 `transform-box:fill-box`，旋轉、縮放的中心點才會落在圖形自己身上。
- SVG 的 `<animate>`、`<animateTransform>` 不會動，不要用。`<set>` 和 `<animateMotion>` 實測會動，要讓圖形沿著曲線走時可以用 `<animateMotion>`。
- `@property` 的 syntax 一定要寫 `<angle>` 這類字，會觸發第 3 條規則，不要用。需要轉動漸層光邊時，改成轉一塊比外框大的 `::before` 漸層，做法在 patterns.md。
- 捲動到才淡入：把 `animation-timeline:view()` 包在 `@supports` 裡，不支援的環境就照常直接顯示，不會整段消失。
- GIF 和動態 WebP 會動，但 base64 很吃字數：160×80、12 格的小 GIF 就約 2 萬字元，同一段做成 WebP 不到一半。留給 CSS 做不到的效果，能放上網路就改用網址。`<video>` 在 App 裡不能用，沒辦法拿來代替 GIF。
- 加上 `@media (prefers-reduced-motion: reduce)` 把持續播放的動畫關掉。

## 字型

- 首選 Google Fonts，用 `<style>` 裡的 `@import url('https://fonts.googleapis.com/css2?…')` 載入。`<link>` 實測也有效，但官方列為會移除，之後可能失效。網址加 `&text=` 只下載用到的字，載入快，也不佔檔案字數。`&text=` 要包含所有使用這個字型的字，之後改了文字就要一起更新網址，漏掉的字會退回系統字型。
- 標題要用特殊字型、又不想依賴外部網站時，可以把只含那幾個字的 woff2 用 data: 內嵌。一句十幾個字約 6,600 字元，只適合標題。取得方式見 [references/patterns.md](references/patterns.md) 的「把標題字型包進檔案」。
- 字型堆疊最後一定要接系統字型，例如 `"Noto Serif TC","Songti TC",serif`，字型載不到時才不會變成預設字體。

## 圖片

- `<img>` 加上 `width`、`height` 屬性，圖片載入前版面才不會跳動；再用 `width:100%;height:auto` 或 `aspect-ratio` 加 `object-fit:cover` 控制實際大小。
- 想降低被長按存圖的機會，可以在圖片加 `pointer-events:none;-webkit-user-drag:none`，外層加 `-webkit-user-select:none;user-select:none;-webkit-touch-callout:none`。這只是增加難度，擋不住截圖。
- SVG 圖形直接畫出來，不要用 `<use>` 重複引用。漸層、濾鏡、clipPath、mask 可以用 `url(#id)` 參照，id 取不會跟頁面其他地方重複的名字。
- data: 的 SVG 背景圖寫在 `<style>` 裡時，SVG 原始碼的 `<` 會觸發第 3 條規則，要先把 `<` 編碼成 `%3C`，做法見 patterns.md 的「data: SVG 背景圖」。

## 省字數

樣式全寫在 style 屬性裡很佔字數：實測一份 48,010 字元的長角色頁，style 屬性就佔了 28,611。超過上限時依序處理：

1. 重複的樣式改成 class。
2. 內嵌圖片改用網址。
3. 刪掉縮排、換行和 CSS 註解。
4. 合併只差一兩個屬性的 class。

字數一律用字元數計算，例如 Python 的 `len(text)`。

## 窄螢幕排版

- 並排的區塊用 `flex-wrap`，或 `@media (max-width: 520px)` 改成上下排。
- 中文短句結尾容易落單一兩個字：外層加 `text-wrap:pretty`，還是落單的句子，把最後幾個字包進 `white-space:nowrap` 的 span。
- 寬度大於螢幕的內容（平面圖、長表格）放進 `overflow-x:auto` 的容器，讓它在容器裡左右滑，不要撐開整頁。
- 浮動按鈕、固定的頂端列做不到：`position:fixed` 會跟著內容捲動，位置也會跑到 HTML 區塊外框的角落。要讓標題在捲動時黏住，可以在 `overflow:auto` 的框裡用 `position:sticky`，實測過的就是這種框內捲動。

## 還沒測過的寫法

下面這些還沒在 App 裡確認過。要用之前先做測試卡給使用者試，確認後補進 [references/support.md](references/support.md)：

- `@font-face` 直接指向 fonts.gstatic.com
- `<style>` 裡的 `<` 後面接空格以外的符號（例如 `<=`）或中文
- `<details name>` 加絕對定位、標題排成一列的分頁（兩種寫法各自可用，合起來還沒測過）
- `.外層:has(.按鈕:focus)` 控制頁面其他地方的內容（`:has()` 和 `:focus` 各自可用，合起來還沒測過）

support.md 各表格標成「未測」的就是這些。

## 檢查腳本

`python scripts/check_html.py 檔案.html [更多檔案…]`，檔名可以用 `*`。

只用 Python 標準函式庫。先印出字數，以及 `<style>`、style 屬性、data: 內嵌各佔多少，再列出：

- **錯誤**（一定要改）：超過 50,000 字元、`<script>`、`on…=` 事件屬性、`javascript:` 網址、`<style>` 內容有 `<` 接英文字母、數字、底線、`/` 或 `!`、`@property`、Google Fonts 以外的 `@import`、`<button>`、`<form>`、`<textarea>`、`<select>`、`<base>`、`<frame>`、`<object>`、`<embed>`、`<slot>`、popover、`<iframe>`、`<video>`、`<audio>`、SVG 的 `<use>`、`<animate>`、`<animateTransform>`（包在 data: 圖片裡的也算）、`#錨點` 連結、`:target`、`position:fixed`、相對路徑的資源。
- **警告**（確認過再決定）：字數超過 45,000、`<link>`（實測有效，但官方列為會移除，建議改 `@import`）、`<style>` 內容有 `<` 接其他字元（接空格實測沒問題，其他沒測過）、`@font-face` 指向 data: 以外的網址、`http://` 資源、包在 data: 圖片裡的 `<set>`／`<animateMotion>`（沒測過）。
- `<head>` 裡的 `<meta>` 不會列出：貼進 App 會被移除，但不影響顯示。
- **參考**：2,000 字元以上的 data: 內嵌內容，方便找出最佔字數的地方。

有錯誤時結束代碼是 1，沒有錯誤是 0。
