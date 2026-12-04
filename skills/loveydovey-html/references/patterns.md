# 常用寫法

第 1 到 12 節和第 14 節的寫法都在 App 裡實測過，例外有三個：第 3 節的「排成一列的分頁」、第 5 節用 `:has()` 控制其他地方的寫法，這兩種是各自實測過的寫法組合起來，還沒單獨測過；第 11 節改用 `@import`，`<link>` 也實測有效，但官方列為會移除。第 13、15、16、17 節也還沒單獨測過，用的都是不支援時頂多沒效果、不會弄壞版面的寫法。第 18 節的單選按鈕分頁 2026-12-03 實測有效。顏色、文字只是示意，換成自己的內容即可。CSS 片段放進頁面的 `<style>`，HTML 片段放進內容。

## 目錄

1. 自我回報標籤（測試卡）
2. 用 Python 產生檔案時的檢查
3. 收合段落，一次只開一個（含排成一列的分頁）
4. 展開時慢慢滑開
5. 點一下顯示
6. 按住回饋
7. 左右滑動相簿
8. 捲動到才淡入
9. 讓 SVG 圖形動起來
10. 旋轉光邊
11. Google Fonts 只載用到的字
12. 把標題字型包進檔案
13. data: SVG 背景圖
14. 寬內容在框裡左右滑
15. 句尾不落單
16. 降低被長按存圖的機會
17. 減少動態效果
18. 單選按鈕分頁

## 1. 自我回報標籤（測試卡）

要確認一種沒測過的寫法時，做一張測試卡請使用者貼進 App。卡片右上角放一個標籤：預設是紅色「✕ 被擋」，要測的寫法真的生效時，才換成綠色「✓ 可用」。

```html
<style>
.card{margin-top:16px;padding:16px;border:1px solid #ffffff2b;border-radius:6px}
.head{display:flex;align-items:center;gap:10px}
.ttl{flex:1;min-width:0;font-weight:700}
.pill{display:inline-grid;flex:none}
.pill>span{grid-area:1/1;padding:2px 10px;border-radius:999px;font-size:12px;line-height:20px;color:#fff;text-align:center;white-space:nowrap}
.pill .x{background:#8a2433}
.pill .x.tap{background:#55506a}
.pill .v{background:#1f7a4d;opacity:0}
/* A：選擇器生效才翻成綠色 */
.t-a:has(.probe) .x{opacity:0}
.t-a:has(.probe) .v{opacity:1}
/* B：要點的互動，點了才翻成綠色 */
.t-b:focus-within .x{opacity:0}
.t-b:focus-within .v{opacity:1}
</style>

<div class="card t-a">
  <div class="head"><span class="ttl">A　:has() 選擇器</span><span class="pill"><span class="x">✕ 被擋</span><span class="v">✓ 可用</span></span></div>
  <i class="probe"></i>
</div>
<div class="card t-b">
  <div class="head"><span class="ttl">B　點一下</span><span class="pill"><span class="x tap">點點看</span><span class="v">✓ 可用</span></span></div>
  <span tabindex="0">點我</span>
</div>
```

- 兩個標籤疊在同一格，預設露出紅色。寫法被擋掉時綠色不會出現，不會誤判成可用。
- 要點的項目，紅色換成灰色「點點看」，點了變綠。
- 動畫、字型這類沒辦法自動判斷的，在卡片上寫清楚「應該看到什麼」，請使用者用眼睛看。同時測幾種字型載入方式時，每種用外觀差很多的字型，哪一行變了就知道是哪種寫法有效。
- 每張卡標上字母，請使用者回報「哪幾格不行」就好。
- 整頁變成沒有樣式的純文字、紅綠兩個標籤並排露出來，代表整個 `<style>` 被拿掉了，先檢查樣式裡有沒有 `<`。

## 2. 用 Python 產生檔案時的檢查

樣式和內容分開組，寫入前檢查兩件事：樣式裡沒有 `<`，整份不超過 5 萬字元。

```python
from pathlib import Path

STYLE = '''
.page{max-width:720px;margin:0 auto;padding:40px 20px;box-sizing:border-box}
'''
CONTENT = '<h1>標題</h1><p>內容</p>'

assert '<' not in STYLE, '樣式裡有 <，App 會把整段樣式拿掉'
doc = ('<!doctype html>\n<html lang="zh-Hant-TW">\n<head>\n<meta charset="utf-8">\n'
       '<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>頁面名稱</title>\n</head>\n'
       f'<body style="margin:0">\n<div class="page"><style>{STYLE}</style>{CONTENT}</div>\n</body>\n</html>\n')
assert len(doc) < 50000, f'{len(doc):,} 字元，超過上限'
Path('page.html').write_text(doc, encoding='utf-8', newline='\n')
```

寫好後再跑一次 `python scripts/check_html.py page.html`。

## 3. 收合段落，一次只開一個

同一組 `<details>` 給相同的 `name`，打開一個時其他會自動收起，可以拿來代替分頁切換。預設要打開的那個加 `open`。

```html
<style>
.acc{border-top:1px solid #ffffff26}
.acc summary{padding:12px 4px;cursor:pointer;list-style:none}
.acc summary::-webkit-details-marker{display:none}
.acc summary::after{content:"＋";float:right}
.acc[open] summary::after{content:"－"}
.acc .body{padding:0 4px 14px}
</style>

<details class="acc" name="chapter" open><summary>第一章</summary><div class="body">第一章的內容</div></details>
<details class="acc" name="chapter"><summary>第二章</summary><div class="body">第二章的內容</div></details>
<details class="acc" name="chapter"><summary>第三章</summary><div class="body">第三章的內容</div></details>
```

不支援 `name` 的舊瀏覽器會變成可以同時打開好幾個，內容一樣讀得到。

### 排成一列的分頁

上面的寫法每個標題都在自己的內容上方，打開後是上下排。想讓標題像分頁鈕一樣排成一列、內容出現在下方，就把 `<summary>` 用絕對定位移到同一列：

```html
<style>
.tabs{position:relative;padding-top:52px}
.tabs summary{position:absolute;top:0;box-sizing:border-box;width:calc((100% - 16px)/3);height:40px;padding:0 4px;border:1px solid #f0c36a80;border-radius:999px;line-height:38px;text-align:center;white-space:nowrap;overflow:hidden;cursor:pointer;list-style:none;-webkit-tap-highlight-color:transparent;-webkit-user-select:none;user-select:none}
.tabs summary::-webkit-details-marker{display:none}
.tabs details:nth-child(1) summary{left:0}
.tabs details:nth-child(2) summary{left:calc((100% - 16px)/3 + 8px)}
.tabs details:nth-child(3) summary{right:0}
.tabs details[open] summary{background:#f0c36a;color:#1a1a22;pointer-events:none}
</style>

<div class="tabs">
  <details name="tab" open><summary>第一頁</summary><div>第一頁的內容</div></details>
  <details name="tab"><summary>第二頁</summary><div>第二頁的內容</div></details>
  <details name="tab"><summary>第三頁</summary><div>第三頁的內容</div></details>
</div>
```

- `details name` 和絕對定位各自在 App 裡實測過，合起來排成一列還沒單獨測過。第一次用時請使用者貼進 App 確認。
- `.tabs` 的 `padding-top` 要比標題高度（40px）多一點，內容才不會被標題蓋住。
- 打開的那個標題加了 `pointer-events:none`，再點一次不會收起來，畫面上永遠有一頁是打開的，跟一般分頁一樣。
- 標籤要短：320px 寬的手機上，每個標籤大約只放得下 5 個 15px 的字。放不下就縮小字級，或改回上面的上下排寫法。
- 改成 4 個分頁時，寬度改成 `calc((100% - 24px)/4)`，第 2、3 個的 `left` 分別是 `calc((100% - 24px)/4 + 8px)`、`calc((100% - 24px)/2 + 16px)`，最後一個用 `right:0`。
- 不支援 `name` 的舊瀏覽器可以同時打開好幾頁，內容會依序往下排，標題列不受影響。

## 4. 展開時慢慢滑開

```css
:root{interpolate-size:allow-keywords}
.slide::details-content{height:0;overflow:clip;transition:height .4s ease,content-visibility .4s allow-discrete}
.slide[open]::details-content{height:auto}
```

把 `slide` 加在 `<details>` 上。不支援的環境會直接打開，不影響閱讀。

## 5. 點一下顯示

元素加 `tabindex="0"` 就能被點選，點了之後套用 `:focus`。點到別處會失去焦點，內容也跟著收回，所以適合「點了看一下」的效果；要一直留著的內容改用 `<details>`。

緊接在後面的內容，用 `+` 就能控制：

```html
<style>
.tap{display:inline-block;padding:6px 16px;border:1px solid currentColor;border-radius:999px;cursor:pointer;outline:none;-webkit-tap-highlight-color:transparent}
.tap:focus{background:#f0c36a;color:#1a1a22}
.more{max-height:0;overflow:hidden;opacity:0;transition:max-height .5s,opacity .5s}
.tap:focus + .more{max-height:200px;opacity:1}
</style>

<span class="tap" tabindex="0">點我</span>
<div class="more">點了之後才出現的文字。</div>
```

要控制頁面上其他地方的內容，例如點圖上的地點、下方出現說明，用外層的 `:has()`。`:has()` 和 `:focus` 各自實測過，這樣合起來用還沒單獨測過：

```html
<style>
.stage{position:relative;aspect-ratio:16/9;background:#2a2733;border-radius:8px}
.spot{position:absolute;width:40px;height:40px;margin:-20px 0 0 -20px;border-radius:50%;background:#ffffff40;cursor:pointer;outline:none;-webkit-tap-highlight-color:transparent}
.spot:focus{background:#f0c36a}
.info>div{display:none;padding:12px 4px}
.info .hint{display:block}
.map:has(.spot:focus) .hint{display:none}
.map:has(.s1:focus) .i1,
.map:has(.s2:focus) .i2{display:block}
</style>

<div class="map">
  <div class="stage">
    <span class="spot s1" tabindex="0" style="left:25%;top:40%"></span>
    <span class="spot s2" tabindex="0" style="left:70%;top:60%"></span>
  </div>
  <div class="info">
    <div class="hint">點圖上的圓點看說明</div>
    <div class="i1">第一個地點的說明</div>
    <div class="i2">第二個地點的說明</div>
  </div>
</div>
```

## 6. 按住回饋

```css
.press{display:block;padding:18px;border-radius:8px;background:#2a2733;text-align:center;cursor:pointer;transition:background-color .15s,transform .15s;-webkit-tap-highlight-color:transparent;-webkit-user-select:none;user-select:none}
.press:active{background:#f0c36a;color:#1a1a22;transform:scale(.96)}
```

實測時元素有加 `tabindex="0"`：`<div class="press" tabindex="0">按住我</div>`。

## 7. 左右滑動相簿

```html
<style>
.gallery{display:flex;gap:10px;overflow-x:auto;scroll-snap-type:x mandatory;overscroll-behavior-x:contain;scrollbar-width:none}
.gallery::-webkit-scrollbar{display:none}
.gallery img{flex:0 0 78%;width:78%;height:auto;aspect-ratio:4/5;object-fit:cover;border-radius:8px;scroll-snap-align:center}
</style>

<div class="gallery">
  <img src="https://example.com/photo-1.jpg" alt="" width="600" height="750">
  <img src="https://example.com/photo-2.jpg" alt="" width="600" height="750">
  <img src="https://example.com/photo-3.jpg" alt="" width="600" height="750">
</div>
```

每張只佔 78% 寬，露出下一張的邊緣，讀者才知道可以滑。

## 8. 捲動到才淡入

```css
@supports (animation-timeline:view()){
  .reveal{animation:reveal linear both;animation-timeline:view();animation-range:entry 0% entry 60%}
}
@keyframes reveal{from{opacity:0;translate:0 24px}to{opacity:1;translate:0 0}}
```

- `animation-timeline` 要寫在 `animation` 後面，不然會被 `animation` 的簡寫重設。
- 包在 `@supports` 裡，不支援的環境直接顯示內容，不會一直停在透明。

## 9. 讓 SVG 圖形動起來

SVG 的 `<animate>`、`<animateTransform>` 不會動，改用頁面樣式的 `@keyframes` 加 class：

```html
<style>
.spin{transform-box:fill-box;transform-origin:center;animation:spin 8s linear infinite}
.draw{stroke-dasharray:300;stroke-dashoffset:300;animation:draw 3s ease-in-out infinite}
.flicker{transform-box:fill-box;transform-origin:50% 100%;animation:flicker .2s ease-in-out infinite alternate}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes draw{60%,100%{stroke-dashoffset:0}}
@keyframes flicker{to{transform:scaleY(1.1)}}
</style>

<svg viewBox="0 0 200 100" width="200" height="100" aria-hidden="true">
  <path class="draw" d="M10 80 Q100 0 190 80" fill="none" stroke="#f0c36a" stroke-width="3"/>
  <g class="spin"><rect x="85" y="35" width="30" height="30" fill="none" stroke="#9ad" stroke-width="2"/></g>
  <ellipse class="flicker" cx="170" cy="70" rx="8" ry="16" fill="#f59a2a"/>
</svg>
```

- `transform-box:fill-box` 讓旋轉、縮放以圖形自己為中心，不加的話會繞著整張 SVG 的左上角轉。
- `stroke-dasharray` 要大於等於線條長度，線才會從無到有畫出來。
- 元素本身有 `transform` 屬性時，CSS 的 `transform` 會蓋掉它。這時外面再包一層 `<g>`，屬性留在裡面，動畫放在外層。
- 要讓圖形沿著曲線走，用實測會動的 `<animateMotion>`，`path` 寫要走的路線：

```html
<svg viewBox="0 0 200 100" width="200" height="100" aria-hidden="true">
  <path d="M10 80 Q100 0 190 80" fill="none" stroke="#ffffff33"/>
  <circle r="6" fill="#f0c36a"><animateMotion path="M10 80 Q100 0 190 80" dur="3s" repeatCount="indefinite"/></circle>
</svg>
```

## 10. 旋轉光邊

框的邊緣有一道光一直繞圈。做法是在框後面放一塊比框大很多的圓錐漸層，讓它轉。

```css
.ring{position:relative;padding:2px;border-radius:12px;overflow:hidden;isolation:isolate}
.ring::before{content:"";position:absolute;left:50%;top:50%;z-index:-1;width:150vmax;aspect-ratio:1;translate:-50% -50%;background:conic-gradient(#f0c36a,#1a1a22 30%,#9ad 50%,#1a1a22 70%,#f0c36a);animation:spin 4s linear infinite}
.ring>div{position:relative;padding:18px;border-radius:10px;background:#22202b}
@keyframes spin{to{transform:rotate(360deg)}}
```

```html
<div class="ring"><div>框裡的內容</div></div>
```

- 漸層方塊要比框的對角線長，轉動時四個角才不會露出空白，所以寬度設得很大，再用 `overflow:hidden` 裁掉。
- 網路上常見的另一種做法是用 `@property` 讓漸層角度動，但它的 `syntax` 要寫 `<angle>`，會讓整段樣式被拿掉，不能用。

## 11. Google Fonts 只載用到的字

用 `<style>` 裡的 `@import` 載入，網址加 `&text=`，只下載這些字，字型檔小很多。字串要網址編碼。`<link>` 實測也有效，但官方列為會移除，之後可能失效。

```python
from urllib.parse import quote

def gfont_import(family, text):
    chars = ''.join(sorted(set(text)))
    return ("<style>@import url('https://fonts.googleapis.com/css2?family="
            f"{family}&text={quote(chars)}');</style>")

print(gfont_import('Noto+Serif+TC:wght@700', '要用這個字型的所有文字'))
```

`@import` 單獨放一個 `<style>`，而且要在那個區塊的最前面。萬一這段被拿掉，只會退回系統字型，不會連累主要樣式。

```css
.title{font-family:"Noto Serif TC","Songti TC","PMingLiU",serif;font-weight:700}
```

- `text` 要包含所有使用這個字型的字。之後改了文字，網址也要一起更新，漏掉的字會退回系統字型。

## 12. 把標題字型包進檔案

不想依賴外部網站時，可以把只含標題用字的 woff2 用 data: 內嵌。十幾個字約 6,600 字元，只適合標題。

```python
import base64
import re
import urllib.request
from urllib.parse import quote

# Google Fonts 依瀏覽器決定給哪種格式，帶一般瀏覽器的 User-Agent 才會拿到 woff2
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36'

def fetch(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA})).read()

text = '標題用到的字'
css = fetch('https://fonts.googleapis.com/css2?family=Noto+Serif+TC:wght@900&text=' + quote(text)).decode()
woff2 = fetch(re.search(r'src: url\((.*?)\)', css)[1])
face = ('@font-face{font-family:TitleFont;font-weight:900;src:url(data:font/woff2;base64,'
        + base64.b64encode(woff2).decode() + ") format('woff2')}")
```

把 `face` 放進 `<style>`，標題用 `font-family:TitleFont,serif;font-weight:900`。

## 13. data: SVG 背景圖

背景圖寫在 `<style>` 裡時，SVG 原始碼的 `<` 會觸發整段樣式被拿掉，一定要編碼。網址編碼比 base64 短：

```python
from urllib.parse import quote

def svg_data(svg):
    return 'data:image/svg+xml,' + quote(svg, safe=" /:='.,-")

dot = "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 20'><circle cx='10' cy='10' r='1.5' fill='#ffffff33'/></svg>"
print(f'.bg{{background:url("{svg_data(dot)}") 0 0/20px 20px}}')
```

- SVG 裡的屬性用單引號，外面的 `url("…")` 用雙引號，引號才不會衝突。
- `<` 變成 `%3C`、`#` 變成 `%23`，產生的 CSS 裡就沒有 `<` 了。

## 14. 寬內容在框裡左右滑

平面圖、長表格這類比螢幕寬的內容，放進可以左右滑的框，不要撐開整頁。螢幕不夠寬時才顯示提示：

```html
<style>
.wide{overflow-x:auto}
.wide>svg{display:block;width:max(100%,540px);height:auto}
.wide-hint{font-size:12px;opacity:.7;text-align:center}
@media (min-width:600px){.wide-hint{display:none}}
</style>

<div class="wide-hint">左右滑動看完整的圖</div>
<div class="wide"><svg viewBox="0 0 540 300">……</svg></div>
```

`600px` 是內容最小寬度 540 加上頁面左右留白，依實際版面調整。

## 15. 句尾不落單

窄螢幕上，中文句子最後一兩個字常常單獨掉到下一行。

```css
.page{text-wrap:pretty}
.nw{white-space:nowrap}
```

```html
<p>這一句的最後幾個字<span class="nw">不要分開。</span></p>
```

先在外層加 `text-wrap:pretty`，在 320px 和 390px 寬各看一次，還是落單的句子，再把最後幾個字包進 `nw`。只包最後幾個字就好，包太長在窄螢幕會撐出橫向捲動。

## 16. 降低被長按存圖的機會

```css
.photo{-webkit-user-select:none;user-select:none;-webkit-touch-callout:none}
.photo img{display:block;width:100%;height:auto;pointer-events:none;-webkit-user-drag:none}
```

這只是增加一點難度，擋不住截圖。相簿裡的圖片加了 `pointer-events:none` 仍然可以左右滑，滑動的是外面的框。

## 17. 減少動態效果

手機開啟「減少動態效果」時，把一直播放的動畫停掉。列出會循環播放的 class：

```css
@media (prefers-reduced-motion:reduce){
  .spin,.draw,.flicker,.ring::before{animation:none}
}
```

`.draw` 停掉後會停在線條還沒畫出來的狀態，需要的話另外補一條 `.draw{stroke-dashoffset:0}` 寫在同一個 `@media` 裡。

## 18. 單選按鈕分頁

官方清單列「CSS 分頁（單選・核取方塊）」可以用，2026-12-03 也實測有效（早期實測曾經沒反應，推測 App 之後改過版）。跟第 3 節的 `<details name>` 比，標籤列可以自由排版，再點一次也不會收起來。

```html
<style>
.rt>input{position:absolute;opacity:0;pointer-events:none}
.rt-bar{display:flex;gap:8px}
.rt-bar>label{flex:1;padding:8px 4px;border:1px solid #f0c36a80;border-radius:999px;text-align:center;cursor:pointer;-webkit-tap-highlight-color:transparent;-webkit-user-select:none;user-select:none}
.rt-page{display:none;padding:14px 4px}
#rt1:checked~.rt-bar>[for=rt1],
#rt2:checked~.rt-bar>[for=rt2],
#rt3:checked~.rt-bar>[for=rt3]{background:#f0c36a;color:#1a1a22}
#rt1:checked~.p1,
#rt2:checked~.p2,
#rt3:checked~.p3{display:block}
</style>

<div class="rt">
  <input type="radio" name="rt" id="rt1" checked>
  <input type="radio" name="rt" id="rt2">
  <input type="radio" name="rt" id="rt3">
  <div class="rt-bar"><label for="rt1">第一頁</label><label for="rt2">第二頁</label><label for="rt3">第三頁</label></div>
  <div class="rt-page p1">第一頁的內容</div>
  <div class="rt-page p2">第二頁的內容</div>
  <div class="rt-page p3">第三頁的內容</div>
</div>
```

- `<input>` 要放在標籤列和內容前面，而且跟它們同一層，`~` 才選得到。
- 同一頁有好幾組分頁時，`name` 和 `id` 每組都要不一樣。
- `<input>` 不要包在 `<form>` 裡，`<form>` 官方列為會移除。
- 如果 App 的官方範本「分頁・展開」寫法跟這裡不同，以範本為準。
