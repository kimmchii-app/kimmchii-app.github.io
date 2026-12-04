# 支援狀況總表

這份清單來自實際貼進卿卿我我 App 的測試檔。「可用」是在 App 裡看得到效果，「不能用」是貼上後被拿掉或點了沒反應，「未測」是還沒在 App 裡確認過。

結果只代表測試當時的 App 版本和測試用的裝置。比較新的 CSS 寫法（`:has()`、`animation-timeline`、`::details-content`）在舊手機上可能不支援，寫的時候要讓不支援的情況也能正常閱讀。

## 目錄

- 官方清單
- App 怎麼過濾
- `<style>` 裡的 `<`
- 樣式
- 動畫
- 互動
- 字型
- 圖片與媒體
- 字數參考
- 怎麼補充新結果

## 官方清單

App 編輯頁「可以用與不能用的」展開後的內容（2026 年 12 月抄錄）：

- **可以用**：HTML、`<style>` 裡的 CSS、https:// 圖片、Google Fonts、CSS 動畫、展開 `<details>`、CSS 分頁（單選・核取方塊）
- **會被移除**：JavaScript、onclick 之類的屬性、外部 CSS @import、`<script>`、`<link>`、`<meta>`、`<base>`、`<form>`、`<textarea>`、`<select>`、`<button>`、`<iframe>`、`<frame>`、`<object>`、`<embed>`、`<slot>`
- 最多可以寫 50,000 字

編輯頁還有兩個範本：「角色資料卡」和「分頁・展開」。官方範本的寫法一定能用，遇到官方說可用、實測卻沒效果的寫法，可以請使用者把範本的 HTML 貼過來對照。

官方清單跟早期實測有三項不一致，2026-12-03 用 [conflict-test.html](conflict-test.html) 在編輯角色頁的預覽重測：

1. `<link>`：官方列為會移除，但重測仍有效（Google Fonts，放在 body 裡）。能用，但之後可能失效，首選 `@import`。
2. `@import`：官方列「外部 CSS @import」會被移除，又列「Google Fonts」可以用；重測 `@import` Google Fonts 有效，Google Fonts 是例外。
3. 單選按鈕、核取方塊：官方列「CSS 分頁（單選・核取方塊）」可以用，早期實測點了沒反應；重測有效，`<input>` 和 `<label for>` 都會留下。

App 再改版、這幾項突然失效時，可以再貼一次 conflict-test.html 確認。

官方清單只列大類，沒提到的項目（`<video>`、`<audio>`、SVG `<use>`、`<animate>`、popover、錨點連結、`position:fixed`、`<style>` 裡的 `<` 等）以下方實測結果為準。

## App 怎麼過濾

App 顯示前會先清理 HTML。從測試結果推測，行為跟常見的 HTML 淨化函式庫 DOMPurify 很像：

- 標籤和屬性有白名單，不在名單上的直接拿掉，例如 `<script>`、`onclick` 這類事件屬性、`<iframe>`、SVG 的 `<use>`、`<animate>`、`<animateTransform>`。
- `<style>` 的內容只要出現像標籤的字，整個 `<style>` 都會被拿掉，見下一節。
- 個別 CSS 屬性不會被檢查。目前測過的 CSS 屬性都能用；沒測過的屬性能不能用，多半取決於裝置的瀏覽器支不支援，跟 App 無關。
- `<button>` 會被移除，頁內錨點連結點了沒反應。`<input>` 的勾選框、單選按鈕會留下，可以做 CSS 分頁。

## `<style>` 裡的 `<`

- **實測**：CSS 註解裡寫了 `<style>`，加上 `@property` 寫了 `syntax:"<angle>"`，整個 `<style>` 被拿掉，頁面變成沒有樣式的純文字。刪掉這兩處後重貼就正常。
- **實測**：`@media (width<100000px)` 這種 `<` 後面直接接數字的範圍寫法，也會讓整個 `<style>` 被拿掉，同一個區塊裡的其他規則一起失效。寫成 `(width < 100000px)`，`<` 前後留空格，就正常。
- **實測**：被拿掉的只有出問題的那個 `<style>` 區塊，寫在其他 `<style>` 區塊的規則照常生效。
- **推測**：DOMPurify 的判斷是 `<` 後面接英文字母、數字、底線、`/` 或 `!`。接空格已經實測沒問題；接其他符號（例如 `<=`）或中文還沒測過。
- `>` 不受影響，子選擇器 `.a>.b` 照常可用。

最保險的做法是 `<style>` 裡完全不出現 `<`：

- 範圍查詢改用 `max-width`、`min-width`。一定要用範圍寫法時，`<` 前後留空格。
- 沒把握的樣式放進獨立的 `<style>` 區塊，就算被拿掉也不會連累其他樣式。
- data: 的 SVG 圖片把 `<` 寫成 `%3C`，或整段改用 base64，做法見 [patterns.md](patterns.md)。
- CSS 註解不要提到標籤名稱。
- 用程式產生檔案時，寫入前檢查樣式字串裡沒有 `<`。

## 樣式

| 寫法 | 結果 | 備註 |
|---|---|---|
| `<style>` 區塊 | 可用 | 放在 `<body>` 裡；內容不能有 `<` |
| `<style>` 放在 `<head>` | 可用 | |
| `<link>` | 可用 | 2026-12-03 重測 body 裡的 Google Fonts `<link>` 有效；官方列為會移除，之後可能失效，首選 `@import` |
| style 屬性 | 可用 | 最保守的寫法，但很佔字數 |
| class、id 選擇器 | 可用 | |
| `>` 子選擇器 | 可用 | |
| `:root`、CSS 變數 | 可用 | |
| `@media` | 可用 | 用 `max-width`／`min-width` |
| `@media (width < 600px)` 範圍寫法，`<` 前後留空格 | 可用 | |
| `@media (width<600px)` 範圍寫法，不留空格 | 不能用 | 整個 `<style>` 被拿掉 |
| `@supports` | 可用 | |
| `::before`／`::after` | 可用 | |
| `:has()` | 可用 | |
| `backdrop-filter` 毛玻璃 | 可用 | 同時寫 `-webkit-backdrop-filter` |
| `writing-mode` 直排 | 可用 | |
| `position:sticky` | 可用 | |
| scroll-snap | 可用 | |
| `@import` Google Fonts | 可用 | 2026-12-03 重測有效；官方的「外部 CSS @import 會移除」不包括 Google Fonts。單獨放一個 `<style>` |
| `@import` 其他網站的樣式表 | 不能用 | 官方列為會移除 |
| `position:fixed` | 不能用 | 不會固定在螢幕上：會跟著內容捲動，位置對齊 HTML 區塊外框的角落。在編輯頁的預覽測的 |
| `@container` 容器查詢 | 可用 | |
| `@property` | 不能用 | 要有作用就得寫 `syntax:"<angle>"` 這類字，會讓整段樣式被拿掉 |

## 動畫

| 寫法 | 結果 | 備註 |
|---|---|---|
| `@keyframes` | 可用 | |
| `transition` | 可用 | |
| 用 class 讓 inline SVG 元素動 | 可用 | 加 `transform-box:fill-box` |
| `animation-timeline:view()` 捲動淡入 | 可用 | 包在 `@supports` 裡 |
| `::details-content` 展開動畫 | 可用 | 搭配 `interpolate-size:allow-keywords` |
| 轉動 `::before` 漸層做旋轉光邊 | 可用 | |
| data: 內嵌 GIF | 可用 | 很佔字數 |
| data: 內嵌動態 WebP | 可用 | 很佔字數 |
| SVG `<animate>` | 不能用 | |
| SVG `<animateTransform>` | 不能用 | |
| data: 背景圖裡的 SVG 動畫 | 不能用 | 包在背景圖裡一樣不會動 |
| SVG `<set>` | 可用 | 跟 `<animate>` 不同，實測會動 |
| SVG `<animateMotion>` | 可用 | 跟 `<animate>` 不同，實測會動 |

## 互動

| 寫法 | 結果 | 備註 |
|---|---|---|
| `<details>`／`<summary>` | 可用 | |
| `<details name>` | 可用 | 同名的一組一次只開一個 |
| `tabindex="0"` 加 `:focus` | 可用 | 點到別處會失去焦點 |
| `:focus-within` | 可用 | |
| `:active` | 可用 | 實測時元素有加 `tabindex="0"` |
| `<label for>` 加勾選框 | 可用 | 2026-12-03 重測有效；早期實測點了沒反應，推測 App 之後改過版 |
| `<label>` 包住勾選框 | 可用 | 2026-12-03 重測有效 |
| 單選按鈕 radio | 可用 | 2026-12-03 重測有效，`<label for>` 切換分頁；官方也列為可以用 |
| `<button>` | 不能用 | 官方列為會移除 |
| `<form>`、`<textarea>`、`<select>` | 不能用 | 官方列為會移除 |
| `<button popovertarget>`、popover | 不能用 | |
| `<a href="#id">` 頁內連結 | 不能用 | `:target` 也跟著不會觸發 |
| JavaScript（`<script>`、`onclick`） | 不能用 | |
| `<iframe>`、`<frame>` | 不能用 | 實測框內空白；官方列為會移除 |
| 外部連結 `<a href="https://…">` | 可用 | 點了會開新分頁，沒寫 `target="_blank"` 也一樣。在編輯頁的預覽測的 |
| `<details name>` 加絕對定位，標題排成一列當分頁 | 未測 | 兩種寫法各自可用，合起來還沒單獨測過，做法見 [patterns.md](patterns.md) |

## 字型

| 寫法 | 結果 | 備註 |
|---|---|---|
| 裝置內建字型 | 可用 | 字型堆疊最後一定要接系統字型 |
| Google Fonts `<link>` | 可用 | 2026-12-03 重測有效；官方列 `<link>` 會移除，之後可能失效 |
| Google Fonts `@import` | 可用 | 首選。加 `&text=` 只下載用到的字 |
| `@font-face` 用 data: 內嵌 woff2 | 可用 | 只含十幾個字的粗體明體約 6,600 字元 |
| `@font-face` 指向其他網站的字型檔 | 不能用 | 那個網站已開放跨網域讀取（`Access-Control-Allow-Origin: *`）也一樣。原因不明，推測 App 只放行特定字型來源 |
| `@font-face` 直接指向 fonts.gstatic.com | 未測 | 用 `@import` 載入就好 |

## 圖片與媒體

| 寫法 | 結果 | 備註 |
|---|---|---|
| `<img>` 用完整 https 網址 | 可用 | |
| CSS 背景圖用完整 https 網址 | 可用 | |
| data: 圖片（`<img>`、背景圖） | 可用 | 背景圖的 SVG 要編碼，見上方 `<` 規則 |
| inline SVG | 可用 | |
| SVG `<use>` | 不能用 | |
| 相對路徑 | 不能用 | App 裡沒有放檔案的地方，相對路徑找不到檔案 |
| SVG 用 `url(#id)` 參照漸層、濾鏡、clipPath、mask | 可用 | |
| `<picture>` 加 `<source>` | 可用 | |
| `<img srcset>` | 可用 | |
| `<video>` | 不能用 | 有播放鈕、自動播放加靜音兩種寫法都不能用。測試用的是 MDN 的範例影片 |
| `<audio>` | 不能用 | 測試用的是 MDN 的範例音檔 |
| `<object>`、`<embed>` | 不能用 | 官方列為會移除 |

## 其他標籤

| 寫法 | 結果 | 備註 |
|---|---|---|
| `<meta>` | 會被移除 | 官方清單。放在 `<head>` 只為了本機預覽，貼進 App 不影響顯示 |
| `<base>` | 不能用 | 官方列為會移除 |
| `<slot>` | 不能用 | 官方列為會移除 |

## 字數參考

上限是 50,000 字元，以字元數計算。幾個實際量到的大小：

- 160×80、12 格、12 色的 GIF：19,858 字元。
- 同一段動畫做成動態 WebP（品質 55）：8,875 字元，不到 GIF 的一半。
- 只含十幾個字的 Noto Serif TC 粗體 woff2：6,623 字元。
- 一份有 7 張照片、8 個 SVG 圖示、18 個收合段落的長角色頁，樣式全用 style 屬性寫：第一版 57,648 字元，超過上限；精簡寫法後 48,010 字元，其中 style 屬性就佔了 28,611。

## 怎麼補充新結果

用 [patterns.md](patterns.md) 的「自我回報標籤」做測試卡，請使用者貼進 App 回報。確認後把那一列從「未測」改成「可用」或「不能用」，備註寫上實測時的寫法和日期。跟官方清單有關的項目，也要一起更新 SKILL.md 的「官方說法與實測」表和 `scripts/check_html.py`。
