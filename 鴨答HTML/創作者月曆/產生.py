"""產生創作者頁的上圖下曆月曆，MYMI、鴨答、網站首頁各一份。改排程只要動 MONTHS，再跑一次：python 產生.py
輸出：MYMI.html、鴨答.html（貼進平台用）、預覽-MYMI.html、預覽.html（本機看，圖片改讀專案裡的檔案），
網站根目錄的 calendar.js（首頁「公開與事件紀錄月曆」分頁讀這份）
鴨答 2026-12-17 起原則上不再發角色卡，使用者說有公開才加鴨答的標籤；鴨答版 2026-12-31 起恢復產生，月曆內容跟其他版同步"""
import calendar
import datetime
import json
from pathlib import Path

HERE = Path(__file__).parent
BASE = "https://kimmchii.net/images/cal/"
N1, N2 = "Palatino,'Palatino Linotype',Georgia,serif", "'Noto Serif TC','Songti TC','Hiragino Mincho ProN','PMingLiU',serif"
LN = "初一 初二 初三 初四 初五 初六 初七 初八 初九 初十 十一 十二 十三 十四 十五 十六 十七 十八 十九 二十 廿一 廿二 廿三 廿四 廿五 廿六 廿七 廿八 廿九 三十".split()
# 上半圖片：檔名、寬螢幕裁切時對齊的位置、圖片說明
IMG, POS, ALT = "bg-knit.webp", "50% 0", "戴防毒面具、黑藍長髮的人窩在沙發上打毛線，旁邊有南瓜燈和毛線球"
# 點按鈕時瀏覽器會捲動頁面，留這段距離，整張月曆剛好落在畫面下緣，上面看得到圖
JUMP = "max(70px,calc(100vh - 398px))"
SUN, SAT, SUB, LINE = "#ffa08c", "#8fc8ff", "#c3d0da", "rgba(255,255,255,.2)"

FEST = "#ffe9a8"          # 節日和節氣的字，刻意避開三個平台的顏色
# MYMI 創作者頁上限 10,000 字，樣式能共用就共用：會繼承的字色、字級、行高、置中、不換行寫在月份外面那層一次就好，
# 各月份、各格只寫跟這裡不一樣的地方
SHARED = f"color:{SUB};font-size:11px;line-height:18px;white-space:nowrap;text-align:center"
COL7 = "repeat(7,minmax(0,1fr))"
# 平台顏色：角色公開的標籤用，ev 裡寫代號就好，多個平台寫在一起（例如 "LCM"）會切成多色
PLATFORM = {"L": ("卿卿我我", "#ff9fc4"), "C": ("鴨答", "#f5b06c"), "M": ("MYMI", "#cdb4ff"), "F": ("fuwa", "#f7c94f")}   # fuwa 是蜂蜜色
# 已經不再發角色卡的平台：不會有新標籤，月曆上還有它的舊紀錄時才放進顏色說明，那個月份拿掉後就自動消失
RETIRED = {"C"}

# lunar：(這個月 1 號是農曆第幾天, 下個農曆月的 1 號落在幾號, 那個月的名字)
# fest：節日／節氣，會蓋掉當天的農曆；off：放假日（數字變紅）；ev：角色公開 {公開日期: (角色名, 平台代號)}，公開了才加，不預告；
# 同一天公開兩、三個角色就寫成清單 [(角色名, 代號), (角色名, 代號)]，標籤上下疊，那天的農曆／節日字讓出來不顯示
# bg：月曆底色；hot：左右按鈕的顏色
MONTHS = [
 dict(y=2026, m=12, bg="#14293f", hot="#f5b06c",
      lunar=(23, 9, "冬月"), fest={7:"大雪",14:"擁抱情人節",22:"冬至",24:"平安夜",25:"聖誕節",31:"跨年夜"}, off=[25],
      ev={7:("尚川","LCM"), 11:("櫆向","M"), 12:("櫆向","C"), 13:("分手擂台","L"), 18:[("更衣室","M"), ("言鐶舂","M")], 23:("祁楝深","M"), 24:[("分手擂台","M"), ("江懷晝","M"), ("言鐶舂","C")]}),
 dict(y=2027, m=1, bg="#33241d", hot="#ffd98a",
      lunar=(24, 8, "臘月"), fest={1:"元旦",6:"小寒",14:"日記情人節",15:"臘八節",20:"大寒",21:"擁抱日",23:"尾牙"}, off=[1], ev={}),
 dict(y=2027, m=2, bg="#421d2e", hot="#ffb3bd",
      lunar=(25, 6, "正月"), fest={4:"立春",5:"除夕",6:"春節",7:"春節",8:"春節",9:"補假",10:"補假",14:"情人節",19:"雨水",20:"元宵節",28:"和平紀念日"}, off=[5,6,7,8,9,10,28], ev={}),
]

def fill(codes):
    """單一平台是純色；多個平台就平均切成幾段"""
    cs = [PLATFORM[c][1] for c in codes]
    if len(cs) == 1: return cs[0]
    n = len(cs)
    return "linear-gradient(90deg," + ",".join(f"{c} {100*i//n}% {100*(i+1)//n}%" for i, c in enumerate(cs)) + ")"

def events(mo, d):
    """這一天公開的角色，一律回傳清單：沒有是 []，一個是 [(角色名, 代號)]"""
    v = mo["ev"].get(d)
    return [] if v is None else v if isinstance(v, list) else [v]

def lunar(mo, d):
    start, nd, name = mo["lunar"]
    if d < nd: return LN[start + d - 2]
    return name if d == nd else LN[d - nd]

def button(sign, to, hot):
    """鴨答會在連結後面自動加字，外層固定大小＋overflow:hidden，按鈕才不會被撐開"""
    box = "width:36px;height:36px;border-radius:50%;overflow:hidden;font:28px/31px Arial,sans-serif;text-align:center;"
    if not to:
        return f'<div style="{box}color:#fff;opacity:.25">{sign}</div>'
    name = f'{"上" if sign == "‹" else "下"}個月，{to["m"]} 月'
    return (f'<div style="{box}background:{hot}">'
            f'<a href="#user-content-m{to["m"]}" aria-label="{name}" style="display:block;height:36px;color:#1b2530;text-decoration:none">{sign}</a></div>')

def site_button(sign, to, i, hot):
    """網站版用真的按鈕，首頁的 JS 接手捲動；網址的 # 留給分頁用，不能拿來跳月份"""
    box = "box-sizing:border-box;width:36px;height:36px;border-radius:50%;padding:0 0 4px;border:0;font:28px/1 Arial,sans-serif;"
    if not to:
        return f'<div style="{box}line-height:31px;color:#fff;opacity:.25">{sign}</div>'
    name = f'{"上" if sign == "‹" else "下"}個月，{to["m"]} 月'
    return f'<button type="button" data-cal="{i}" aria-label="{name}" style="{box}background:{hot};color:#1b2530;cursor:pointer">{sign}</button>'

def slide_hint(to, left):
    """MYMI 會擋頁內連結，按鈕點了不會動，所以只提示可以滑"""
    if not to:
        return '<div style="flex:1"></div>'
    t = f'‹ 滑到 {to["m"]} 月' if left else f'滑到 {to["m"]} 月 ›'
    return f'<div style="flex:1;text-align:{"left" if left else "right"}">{t}</div>'

def month(ms, k, mode):
    """mode：anchor＝鴨答（錨點按鈕）、hint＝MYMI（只提示可以滑）、site＝網站首頁（JS 按鈕）"""
    mo = ms[k]   # ms：這一版要放的月份，前後月的提示和按鈕只看這幾個月
    g = "grid-area:1/1;display:grid;"   # 四層疊在同一格：星期、日期、農曆、標籤
    wks = calendar.Calendar(6).monthdayscalendar(mo["y"], mo["m"])
    # 六週的月份壓低，各月總高才接近；MYMI 版整體再矮一點。有一天疊兩個標籤時不壓低，不然標籤會蓋到日期數字
    most = max((len(events(mo, d)) for d in mo["ev"]), default=0)
    low = len(wks) == 6 and most < 2
    row = (60, 50)[low] if mode == "hint" else (62, 54)[low]
    if most > 2: row += 4   # 疊三個標籤時每列加高 4px，標籤行高也從 13 收到 12，才不會蓋到日期數字
    lead, days = wks[0].index(1), calendar.monthrange(mo["y"], mo["m"])[1]
    a = b = c = ""
    for d in range(1, days + 1):
        i, w = (lead + d - 1) % 7, (lead + d - 1) // 7
        st = [f"grid-column:{lead+1}"] if d == 1 and lead else []
        col = SUN if i == 0 or d in mo["off"] else SAT if i == 6 else ""
        sa = ";".join(st + ([f"color:{col}"] if col else []))
        # 日期那層本來就是斜體，用 <i> 比 <div> 短；鴨答會拿掉名單外的標籤，<i> 沒測過，日期會黏在一起，所以鴨答版用 <div>
        el = "div" if mode == "anchor" else "i"
        a += f'<{el} style="{sa}">{d}</{el}>' if sa else f"<{el}>{d}</{el}>"
        evs = events(mo, d)
        f = mo["fest"].get(d)
        sb = ";".join(st + ([f'color:{SUN if d in mo["off"] else FEST}'] if f else []))
        t = "" if len(evs) > 1 else f or lunar(mo, d)   # 兩個標籤要疊兩層，農曆那行的位置讓給標籤
        b += f'<div style="{sb}">{t}</div>' if sb else f"<div>{t}</div>"
        at = f"grid-area:{w+1}/{i+1};border-radius:4px;"
        tags = []
        for name, codes in evs:
            n = len(name)
            pad = {1: "34px", 2: "26px", 3: "16px"}.get(n, "clamp(2px,2vw,20px)")   # 字左右留白的總和，短名字留多一點（MYMI 會拿掉 min-width）
            # 寬度直接算出來：字寬加留白；格子窄的時候最寬到格子寬減 3px（相鄰兩天的標籤才有間隔），最窄也比字多 2px。
            # 不能用 % 內距撐寬：MYMI 和首頁都是 border-box，iPhone 會先把 % 內距當 0 算出標籤寬度，再把內距塞進去，
            # 字被擠出標籤外、深色字落在深色底上，看起來就像被切掉（2026-12-29 iPhone 截圖）
            tags.append((f"background:{fill(codes)};width:max({n}em + 2px,min(100% - 3px,{n}em + {pad}))", name))
        if len(tags) == 1:
            c += f'<div style="{at}{tags[0][0]}">{tags[0][1]}</div>'
        elif tags:   # 外框撐滿整格，標籤寬度的 % 才會照格子寬度算
            c += (f'<div style="grid-area:{w+1}/{i+1};justify-self:stretch;display:flex;flex-direction:column;align-items:center;gap:1px;line-height:{13 if len(tags) < 3 else 12}px">'
                  + "".join(f'<div style="border-radius:4px;{s}">{n}</div>' for s, n in tags) + "</div>")
    rows = f"grid:auto-flow {row}px/{COL7};"
    prev = ms[k - 1] if k else None
    nxt = ms[k + 1] if k + 1 < len(ms) else None
    # 錨點放兩層：平台會把 id 加上 user-content- 前綴時，外層剛好對得上；不加前綴時對到內層
    ident, jump, target = "", "", ""
    left, right = slide_hint(prev, True), slide_hint(nxt, False)
    if mode == "anchor":
        ident, jump = f'id="m{mo["m"]}" ', f"scroll-margin-top:{JUMP};"
        target = f'<div id="user-content-m{mo["m"]}" style="position:absolute;inset:0;scroll-margin-top:{JUMP};pointer-events:none"></div>'
        left, right = button("‹", prev, mo["hot"]), button("›", nxt, mo["hot"])
    elif mode == "site":
        ident = f'data-ym="{mo["y"]}-{mo["m"]}" '
        left, right = site_button("‹", prev, k - 1, mo["hot"]), site_button("›", nxt, k + 1, mo["hot"])
    # 字色、字級、置中、不換行從 SHARED 繼承；MYMI 版左右是滑動提示，各自撐開，不用 space-between
    spread = "" if mode == "hint" else "justify-content:space-between;"
    return (f'<div {ident}style="{"position:relative;" if target else ""}flex:0 0 100%;box-sizing:border-box;scroll-snap-align:start;scroll-snap-stop:always;{jump}'
            f'padding:8px 12px 2px;background:{mo["bg"]}">{target}'
            f'<div style="display:flex;{spread}align-items:center;padding-bottom:2px;line-height:30px">{left}'
            f'<div style="font:600 23px/1.2 {N2};color:#fff">{mo["m"]} 月 <span style="font:italic 16px {N1};color:{SUB}">{mo["y"]}</span></div>{right}</div>'
            f'<div style="display:grid;background:repeating-linear-gradient({LINE} 0 1px,transparent 1px {row}px) 0 20px no-repeat">'
            f'<div style="{g}grid:auto/{COL7};height:20px">' + "".join(f"<div>{x}</div>" for x in "日一二三四五六") + "</div>"
            f'<div style="{g}{rows}padding-top:25px;margin-bottom:-5px;font:italic 17px/17px {N1};color:#fff">{a}</div>'
            f'<div style="{g}{rows}padding-top:43px;margin-bottom:-23px;font-size:clamp(9px,max(1.5vw,min(2.8vw,10px)),12px);line-height:12px">{b}</div>'
            f'<div style="{g}grid:repeat({len(wks)},{row}px)/{COL7};padding-top:16px;margin-bottom:4px;align-items:end;justify-items:center;font-size:clamp(9.5px,1.5vw,12px);line-height:14px;color:#1b2530">{c}</div></div></div>')

def build(code, mode, ms=MONTHS):
    if code is None:   # 網站首頁：標題和連結上面的選單都有了，圖上不放字卡。外框寬度和圖片比例寫在 index.html 的 .cal 樣式
        # 圖片上方的平台顏色說明（只有網站版有，鴨答和 MYMI 版不放）；字色跟著首頁的咖啡色。窄手機上間距和色塊跟著縮，四個平台才排得進一列
        used = {c for mo in MONTHS for d in mo["ev"] for _, codes in events(mo, d) for c in codes}
        shown = [PLATFORM[k] for k in PLATFORM if k not in RETIRED or k in used]
        legend = ('<div style="display:flex;flex-wrap:wrap;justify-content:center;gap:4px clamp(10px,3.2vw,18px);max-width:640px;margin:0 auto 14px;font-size:clamp(13px,3.8vw,14px);line-height:1.6">'
                  + "".join(f'<span style="display:inline-flex;align-items:center;gap:6px"><span style="width:clamp(16px,5vw,20px);height:12px;border-radius:4px;background:{c}"></span>{n}</span>'
                            for n, c in shown) + "</div>\n")
        return legend + f'''<div class="cal" style="overflow:hidden;border-radius:14px;background:#0f1a25;color:#fff;font-family:'PingFang TC','Noto Sans TC','Microsoft JhengHei',sans-serif">
<div class="cal-pic" style="position:relative;overflow:hidden"><img src="images/cal/{IMG}" alt="{ALT}" style="position:absolute;top:0;left:0;width:100%;height:100%;margin:0;object-fit:cover;object-position:{POS}"></div>
<div style="position:relative;display:flex;overflow-x:auto;overflow-y:hidden;scroll-snap-type:x mandatory;scroll-behavior:smooth;scrollbar-width:none;{SHARED}">{"".join(month(ms, k, mode) for k in range(len(ms)))}</div>
</div>'''
    site, color = PLATFORM[code]
    tap = mode == "anchor"
    bar = "scrollbar-width:none" if tap else "scrollbar-width:thin;scrollbar-color:#5d7288 #0f1a25"
    a = 'style="color:#fff"'
    # 左下角的字：靠下對齊，鴨答在連結後面加字時會往上長高，不會蓋到月曆
    card = (f'<div style="position:absolute;left:2%;bottom:3%;box-sizing:border-box;width:max(39%,172px);padding:clamp(6px,2vw,14px) clamp(10px,2.4vw,18px);border-radius:12px;background:rgba(13,24,36,.66);-webkit-backdrop-filter:blur(5px);backdrop-filter:blur(5px)">'
            f'<div style="font:600 clamp(22px,5.4vw,38px)/1.25 {N2};letter-spacing:.08em">菜園宇宙</div>'
            f'<div style="display:flex;align-items:center;gap:8px;font-size:clamp(12px,2.2vw,16px);line-height:1.5;padding:2px 0 clamp(2px,1.2vw,8px)"><span style="background:{color};color:#1b2530;font-weight:700;border-radius:4px;padding:0 .45em">{site}</span>平行搬運</div>'
            f'<div style="display:flex;flex-wrap:wrap;gap:0 10px;font-size:clamp(11.5px,1.8vw,14px);line-height:1.9;text-decoration:underline"><a href="https://kimmchii.net" {a}>官方網站</a><a href="https://discord.gg/2vAfyc8fkt" {a}>Discord</a><a href="https://www.plurk.com/kimmchii" {a}>噗浪</a></div></div>')
    return f'''<div style="max-width:640px;margin:0 auto;overflow:hidden;border-radius:14px;background:#0f1a25;color:#fff;font-family:'PingFang TC','Noto Sans TC','Microsoft JhengHei',sans-serif">
<div style="position:relative;overflow:hidden;aspect-ratio:{"3/2" if tap else "8/5"};width:100%"><img src="{BASE}{IMG}" alt="{ALT}" style="position:absolute;top:0;left:0;width:100%;height:100%;margin:0;object-fit:cover;object-position:{POS}">{card}</div>
<div style="position:relative;display:flex;overflow-x:auto;overflow-y:hidden;scroll-snap-type:x mandatory;scroll-behavior:smooth;{bar};{SHARED}">{"".join(month(ms, k, mode) for k in range(len(ms)))}</div>
</div>'''

def upcoming(n):
    """從這個月起算的 n 個月；排程裡已經沒有這個月以後的月份，就放最後 n 個月"""
    now = datetime.date.today()
    start = next((i for i, mo in enumerate(MONTHS) if (mo["y"], mo["m"]) >= (now.year, now.month)), max(len(MONTHS) - n, 0))
    return MONTHS[start:start + n]

# (平台代號, 月份怎麼切換, 輸出檔名, 預覽檔名, 放幾個月)，都從這個月開始放，過去的月份留在首頁。日期過了要重跑一次才會換月
# MYMI 創作者頁上限 10,000 字，三個月放不下，只放兩個月；鴨答先照 15,000 字抓，放三個月
for code, mode, out, view, n in [("M", "hint", "MYMI.html", "預覽-MYMI.html", 2), ("C", "anchor", "鴨答.html", "預覽.html", 3)]:
    html = build(code, mode, upcoming(n))
    (HERE / out).write_text(html, encoding="utf-8")
    (HERE / view).write_text(f'<!doctype html><html lang="zh-Hant"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{PLATFORM[code][0]}創作者月曆預覽</title><body style="margin:0">'
        + html.replace(BASE, "../../images/cal/") + "</body></html>", encoding="utf-8")
    print(out, len(html), "字元")

# 網站首頁：包成 JS，首頁用 <script src="calendar.js"> 讀進來，跟 characters.js 同一種做法
html = build(None, "site")
(HERE.parent.parent / "calendar.js").write_text(
    "// 首頁「公開與事件紀錄月曆」分頁的內容。由 鴨答HTML/創作者月曆/產生.py 產生，不要手改：改排程請改那支腳本的 MONTHS 再跑一次\n"
    "window.CALENDAR_HTML = " + json.dumps(html, ensure_ascii=False) + ";\n", encoding="utf-8")
print("calendar.js", len(html), "字元")
