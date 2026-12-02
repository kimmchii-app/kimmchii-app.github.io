# 支援狀況總表

這份清單來自實際貼進卿卿我我 App 的測試檔。「可用」是在 App 裡看得到效果，「不能用」是貼上後被拿掉或點了沒反應，「未測」是還沒在 App 裡確認過。

結果只代表測試當時的 App 版本和測試用的裝置。比較新的 CSS 寫法（`:has()`、`animation-timeline`、`::details-content`）在舊手機上可能不支援，寫的時候要讓不支援的情況也能正常閱讀。

## 目錄

- App 怎麼過濾
- `<style>` 裡的 `<`
- 樣式
- 動畫
- 互動
- 字型
- 圖片與媒體
- 字數參考
- 怎麼補充新結果

## App 怎麼過濾

App 顯示前會先清理 HTML。從測試結果推測，行為跟常見的 HTML 淨化函式庫 DOMPurify 很像：

- 標籤和屬性有白名單，不在名單上的直接拿掉，例如 `<script>`、`onclick` 這類事件屬性、`<iframe>`、SVG 的 `<use>` 和動畫標籤。
- `<style>` 的內容只要出現像標籤的字，整個 `<style>` 都會被拿掉，見下一節。
- 個別 CSS 屬性不會被檢查。目前測過的 CSS 屬性都能用；沒測過的屬性能不能用，多半取決於裝置的瀏覽器支不支援，跟 App 無關。
- 勾選框、單選按鈕、`<button>` 點了沒反應，頁內錨點連結也沒反應。

## `<style>` 裡的 `<`

- **實測**：CSS 註解裡寫了 `<style>`，加上 `@property` 寫了 `syntax:"<angle>"`，整個 `<style>` 被拿掉，頁面變成沒有樣式的純文字。刪掉這兩處後重貼就正常。
- **推測**：DOMPurify 的判斷是 `<` 後面接英文字母、數字、底線或 `/`，所以 `@media (width<600px)` 這種不留空格的範圍寫法也可能觸發。
- `>` 不受影響，子選擇器 `.a>.b` 照常可用。

最保險的做法是 `<style>` 裡完全不出現 `<`：

- 範圍查詢改用 `max-width`、`min-width`。
- data: 的 SVG 圖片把 `<` 寫成 `%3C`，或整段改用 base64，做法見 [patterns.md](patterns.md)。
- CSS 註解不要提到標籤名稱。
- 用程式產生檔案時，寫入前檢查樣式字串裡沒有 `<`。

## 樣式

| 寫法 | 結果 | 備註 |
|---|---|---|
| `<style>` 區塊 | 可用 | 放在 `<body>` 裡；內容不能有 `<` |
| `<style>` 放在 `<head>` | 未測 | |
| style 屬性 | 可用 | 最保守的寫法，但很佔字數 |
| class、id 選擇器 | 可用 | |
| `>` 子選擇器 | 可用 | |
| `:root`、CSS 變數 | 可用 | |
| `@media` | 可用 | 用 `max-width`／`min-width`，不要用 `<` 的範圍寫法 |
| `@supports` | 可用 | |
| `::before`／`::after` | 可用 | |
| `:has()` | 可用 | |
| `backdrop-filter` 毛玻璃 | 可用 | 同時寫 `-webkit-backdrop-filter` |
| `writing-mode` 直排 | 可用 | |
| `position:sticky` | 可用 | |
| scroll-snap | 可用 | |
| `@import` Google Fonts | 可用 | 寫在 `<style>` 最前面 |
| `@import` 其他網站的樣式表 | 未測 | |
| `position:fixed` | 未測 | 可能蓋到 App 自己的介面 |
| `@container` 容器查詢 | 未測 | |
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
| SVG `<set>`、`<animateMotion>` | 未測 | 跟 `<animate>` 同一類，多半也不會動 |

## 互動

| 寫法 | 結果 | 備註 |
|---|---|---|
| `<details>`／`<summary>` | 可用 | |
| `<details name>` | 可用 | 同名的一組一次只開一個 |
| `tabindex="0"` 加 `:focus` | 可用 | 點到別處會失去焦點 |
| `:focus-within` | 可用 | |
| `:active` | 可用 | 實測時元素有加 `tabindex="0"` |
| `<label for>` 加勾選框 | 不能用 | 點了沒反應 |
| `<label>` 包住勾選框 | 不能用 | |
| 單選按鈕 radio | 不能用 | |
| `<button popovertarget>`、popover | 不能用 | |
| `<a href="#id">` 頁內連結 | 不能用 | `:target` 也跟著不會觸發 |
| JavaScript（`<script>`、`onclick`） | 不能用 | |
| `<iframe>` | 不能用 | 框內空白 |
| 外部連結 `<a href="https://…">` | 未測 | 不知道會在 App 裡開還是跳到瀏覽器 |
| `<details name>` 加絕對定位，標題排成一列當分頁 | 未測 | 兩種寫法各自可用，合起來還沒單獨測過，做法見 [patterns.md](patterns.md) |

## 字型

| 寫法 | 結果 | 備註 |
|---|---|---|
| 裝置內建字型 | 可用 | 字型堆疊最後一定要接系統字型 |
| Google Fonts `<link>` | 可用 | 加 `&text=` 只下載用到的字 |
| Google Fonts `@import` | 可用 | |
| `@font-face` 用 data: 內嵌 woff2 | 可用 | 只含十幾個字的粗體明體約 6,600 字元 |
| `@font-face` 指向其他網站的字型檔 | 不能用 | 那個網站已開放跨網域讀取（`Access-Control-Allow-Origin: *`）也一樣。原因不明，推測 App 只放行特定字型來源 |
| `@font-face` 直接指向 fonts.gstatic.com | 未測 | 用 `<link>` 或 `@import` 載入就好 |

## 圖片與媒體

| 寫法 | 結果 | 備註 |
|---|---|---|
| `<img>` 用完整 https 網址 | 可用 | |
| CSS 背景圖用完整 https 網址 | 可用 | |
| data: 圖片（`<img>`、背景圖） | 可用 | 背景圖的 SVG 要編碼，見上方 `<` 規則 |
| inline SVG | 可用 | |
| SVG `<use>` | 不能用 | |
| 相對路徑 | 不能用 | App 裡沒有放檔案的地方，相對路徑找不到檔案 |
| SVG 用 `url(#id)` 參照漸層、濾鏡、clipPath、mask | 未測 | |
| `<picture>`、`srcset` | 未測 | |
| `<video>`、`<audio>` | 未測 | |

## 字數參考

上限是 50,000 字元，以字元數計算。幾個實際量到的大小：

- 160×80、12 格、12 色的 GIF：19,858 字元。
- 同一段動畫做成動態 WebP（品質 55）：8,875 字元，不到 GIF 的一半。
- 只含十幾個字的 Noto Serif TC 粗體 woff2：6,623 字元。
- 一份有 7 張照片、8 個 SVG 圖示、18 個收合段落的長角色頁，樣式全用 style 屬性寫：第一版 57,648 字元，超過上限；精簡寫法後 48,010 字元，其中 style 屬性就佔了 28,611。

## 怎麼補充新結果

用 [patterns.md](patterns.md) 的「自我回報標籤」做測試卡，請使用者貼進 App 回報。確認後把那一列從「未測」改成「可用」或「不能用」，備註寫上實測時的寫法。
