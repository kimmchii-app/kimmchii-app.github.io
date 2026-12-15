# 常用寫法

沒有 `<style>` 可用，所以每一段都是寫在標籤 `style` 屬性上的版本，可以直接抄。

## 目錄

1. 用 Python 產生檔案
2. data: SVG 當圖示
3. 兩欄資料表
4. 條列
5. 照片
6. 窄螢幕自動換行
7. 寬內容在框裡左右滑
8. 句尾不落單
9. 沒有收合，長頁怎麼撐住
10. 滿版區塊
11. 從鴨答或卿卿我我搬過來
12. 會動的圖

## 1. 用 Python 產生檔案

樣式字串重複很多次，手抄一定會抄錯。先把樣式存成變數，產生 HTML 時套用，寫入前檢查字數。

```python
from pathlib import Path

CARD = ('background:#1a1622;border:1px solid rgba(154,122,226,0.22);'
        'border-radius:12px;padding:13px 15px;margin-bottom:10px;')
TITLE = 'font-weight:700;color:#b79bf0;margin-bottom:2px;'
BODY = 'font-size:14px;color:#a39db2;'

def card(title, body):
    return (f'<div style="{CARD}"><div style="{TITLE}">{title}</div>'
            f'<div style="{BODY}">{body}</div></div>')

doc = '<div style="max-width:560px;margin:0 auto;">' + card('小標', '內文') + '</div>'
assert '<style' not in doc, '有 style 區塊，MYMI 會整段拿掉'
assert len(doc) < 100000, f'{len(doc):,} 字元，超過上限'
Path('page.html').write_text(doc, encoding='utf-8', newline='\n')
```

寫好後再跑一次 `python scripts/check_html.py page.html`。

## 2. data: SVG 當圖示

inline `<svg>` 被擋，但 SVG 編碼成 data: 寫進 CSS 背景圖可以用。這是目前唯一的向量圖示做法。

```python
import base64

svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40">'
       '<circle cx="20" cy="20" r="18" fill="#9a7ae2"/>'
       '<path d="M20 9l3 8h8l-6 5 2 8-7-4-7 4 2-8-6-5h8z" fill="#15151f"/></svg>')
b64 = base64.b64encode(svg.encode('utf-8')).decode('ascii')
icon = (f'<div style="width:22px;height:22px;flex:none;'
        f'background-image:url(data:image/svg+xml;base64,{b64});background-size:cover;"></div>')
```

- 用 base64，不要用 `%3C` 那種百分號編碼，省事也不怕引號打架。
- 一個小圖示大概 200～400 字元，上限 100,000 字元下放十幾個不是問題。
- 圖示要跟文字並排時，外面包 `display:flex;align-items:center;gap:8px;`，圖示那格加 `flex:none`。

## 3. 兩欄資料表

`<table>` 整組標籤都可用，比自己用 `<div>` 排兩欄省字數。

```html
<table style="width:100%;border-collapse:collapse;font-size:14px;">
<tr><td style="width:4.6em;padding:9px 0;color:#6f6556;font-size:13px;vertical-align:top;border-bottom:1px dashed rgba(43,38,32,0.22);">姓名</td>
<td style="padding:9px 0;border-bottom:1px dashed rgba(43,38,32,0.22);">尚川</td></tr>
<tr><td style="width:4.6em;padding:9px 0;color:#6f6556;font-size:13px;vertical-align:top;">身高</td>
<td style="padding:9px 0;">180</td></tr>
</table>
```

- 左欄用 `width` 加 `em` 固定，右欄不設寬度，長內容才會自己換行。
- 右欄文字多的時候左欄要加 `vertical-align:top`，不然標籤會掉到中間。
- 最後一列不要畫底線，表格收尾才乾淨。

## 4. 條列

`<ul>` 可以用，想自己控制符號和縮排才用 `<div>`。

```html
<ul style="margin:0;padding-left:20px;font-size:14px;color:#cfc9dc;">
<li style="margin-bottom:8px;">第一項</li>
<li style="margin-bottom:8px;">第二項</li>
</ul>
```

自己刻的版本，符號可以換成任何字：

```html
<div style="font-size:14px;color:#cfc9dc;margin-bottom:8px;padding-left:16px;text-indent:-16px;">・項目</div>
```

## 5. 照片

`<img>` 的 `width`、`height` 屬性會被拿掉，尺寸一律寫在 `style` 裡。

```html
<img src="https://example.com/a.jpg" alt="說明"
 style="display:block;width:74%;max-width:270px;height:auto;margin:22px auto 0;border-radius:10px;border:1px solid #2a2338;">
```

- `width` 用百分比加 `max-width`，窄螢幕和寬螢幕都成立。
- `display:block` 加 `margin:0 auto` 才會置中。
- 要固定成正方形就用 `aspect-ratio:1/1;object-fit:cover;`，兩個都實測可用。
- `alt` 會顯示出來，破圖時讀者看到的就是這段字，不要寫成檔名。

## 6. 窄螢幕自動換行

沒有 `@media`，所以不能靠斷點切換，要讓版面自己成立。

```html
<div style="display:flex;flex-wrap:wrap;gap:12px;">
<div style="flex:1 1 240px;">左邊</div>
<div style="flex:1 1 240px;">右邊</div>
</div>
```

`flex:1 1 240px` 的意思是「想要 240 寬，放不下就自己換行」。手機上變成上下兩塊，電腦上並排。

## 7. 寬內容在框裡左右滑

詳細說明不是獨立的隔離區，超寬元素會讓**整個介紹頁**左右拉。寬內容一定要自己包一層。

```html
<div style="overflow-x:auto;-webkit-overflow-scrolling:touch;">
<div style="display:flex;gap:10px;width:max-content;">
<img src="https://example.com/1.jpg" alt="一" style="width:150px;border-radius:8px;">
<img src="https://example.com/2.jpg" alt="二" style="width:150px;border-radius:8px;">
</div>
</div>
```

## 8. 句尾不落單

中文在窄螢幕很容易在句尾斷出孤零零的一兩個字。把最後四到六個字包起來：

```html
<div style="font-size:14px;">他能想到的賺錢方法只有兩種：做幾份普通的臨時工，以及一個匿名的<span style="white-space:nowrap">擦邊社群帳號。</span></div>
```

包太長會在窄螢幕撐破版面，四到六個字剛好。

## 9. 沒有收合，長頁怎麼撐住

MYMI 沒有 `<details>`，也沒有分頁，內容只能一次攤開。長頁靠這幾件事撐住：

- **每一區一個小標**，字級比內文大、顏色跟內文分開，讀者捲的時候才找得到位置。
- **區塊之間留白要夠**，`padding:20px 22px 4px` 這種上下不對稱的留白，比畫分隔線自然。
- **換底色分段**，深色頁面裡插一塊淺色卡片（例如人物檔案），視覺上就斷開了。
- **一段最多三到四行**，超過就拆。
- **重點用引言框**：`border-left:2px solid #c9a24a;padding-left:14px;`，不用整段加粗。

## 10. 滿版區塊

`height:100vh` 照螢幕高度算，實測可用，可以做一塊滿版的開場。

```html
<div style="height:100vh;max-height:720px;background:linear-gradient(#9a7ae2,#120f17);border-radius:12px;"></div>
```

記得補 `max-height`，不然在很高的桌機螢幕上會空一大片。`width:100vw` 不要用，它會撐破整個介紹頁。

## 11. 從鴨答或卿卿我我搬過來

**從鴨答搬**：寫法同一套，直接貼就會動。搬完可以回頭做兩件事省字數——自己用 `<div>` 刻的條列換回 `<ul>`，兩欄 flex 換回 `<table>`。另外鴨答靠 Markdown 補的表格和清單，在 MYMI 可以改成標籤，排版更好控制。

**從卿卿我我搬**：要拆掉的東西比較多。

| 卿卿我我的寫法 | 在 MYMI 要改成 |
|---|---|
| `<style>` 區塊 | 每個標籤的 `style` 屬性 |
| `<details>` 收合 | 拆成小區塊攤開 |
| 單選按鈕做的分頁 | 攤開，或刪掉次要內容 |
| `@keyframes` 動畫 | 會動的 SVG 背景圖（見第 12 節） |
| Google Fonts | 裝置內建字型 |
| `@media` | `flex-wrap` 加 `flex:1 1 240px` |
| `::before` 裝飾 | 多放一個 `<div>` |
| data: 內嵌圖片的 `<img>` | 改成 CSS 背景圖，或換成 https 網址 |

搬完一定要跑一次檢查腳本，`class` 屬性最容易忘記刪。

## 12. 會動的圖

頁面上不能寫 `@keyframes`，但背景圖自己可以動。測試卡 09 實測，下面三種寫成 data: 的 CSS 背景圖都會動：

- **SVG**：首選，向量、字數少。`@keyframes` 寫在 SVG 自己的 `<style>` 裡。MYMI 拿掉的是頁面上的 `<style>`，管不到 SVG 檔裡面的。
- **GIF**、**動態 WebP**：點陣動畫。96×32、9 格的小圖約 1,000～1,200 字元，圖一大就很吃字數。

```python
import base64

svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 32">'
       '<style>#d{animation:r 1s linear infinite}'
       '@keyframes r{to{transform:translateX(76px)}}</style>'
       '<rect id="d" x="6" y="12" width="8" height="8" fill="#c9a24a"/></svg>')
b64 = base64.b64encode(svg.encode('utf-8')).decode('ascii')
anim = (f'<div style="width:96px;aspect-ratio:3/1;'
        f'background:url(data:image/svg+xml;base64,{b64}) center/100% 100% no-repeat;"></div>')
```

- 編碼方式跟第 2 節一樣用 base64。改用百分號編碼的話，`#` 一定要寫成 `%23`，不然後面會被當成網址片段切掉。
- 第一格要是完整的畫面。讀者的裝置不播動圖時只會看到第一格；SVG 則會停在沒套動畫的樣子。
- 網址版的動圖（`<img>` 或背景圖放 https 網址）還沒測過。
