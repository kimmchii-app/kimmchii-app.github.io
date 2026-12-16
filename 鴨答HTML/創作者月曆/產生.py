"""產生鴨答創作者頁的上圖下曆月曆。改排程只要動 MONTHS，再跑一次：python 產生.py
輸出：鴨答.html（貼進鴨答用）、預覽.html（本機看，圖片改讀專案裡的檔案），每張底圖一組"""
import calendar
from pathlib import Path

HERE = Path(__file__).parent
BASE = "https://kimmchii.net/images/cal/"
N1, N2 = "Palatino,'Palatino Linotype',Georgia,serif", "'Noto Serif TC','Songti TC','PMingLiU',serif"
LN = "初一 初二 初三 初四 初五 初六 初七 初八 初九 初十 十一 十二 十三 十四 十五 十六 十七 十八 十九 二十 廿一 廿二 廿三 廿四 廿五 廿六 廿七 廿八 廿九 三十".split()
# 上半圖片：(檔名, 寬螢幕裁切時對齊的位置, 圖片說明, 輸出檔名的尾巴)
PICS = [("bg-left.webp", "50% 8%", "深夜的房間，藍色長髮的人端著熱茶打電腦，橘貓睡在腿上", "")]
# 點按鈕時瀏覽器會捲動頁面，留這段距離，整張月曆剛好落在畫面下緣，上面看得到圖
JUMP = "max(70px,calc(100vh - 494px))"
SPELL = "咒語"          # 每週一固定更新
SUN, SAT, SUB, LINE = "#ffa08c", "#8fc8ff", "#c3d0da", "rgba(255,255,255,.2)"

# lunar：(這個月 1 號是農曆第幾天, 下個農曆月的 1 號落在幾號, 那個月的名字)
# fest：節日／節氣，會蓋掉當天的農曆；off：放假日（數字變紅）；ev：排程
# bg：月曆底色；hot：按鈕、節日、排程的重點色
MONTHS = [
 dict(y=2026, m=12, bg="#14293f", hot="#f5b06c",
      lunar=(23, 9, "冬月"), fest={7:"大雪",14:"擁抱情人節",22:"冬至",24:"平安夜",25:"聖誕節",31:"跨年夜"}, off=[25],
      ev={7:"尚川公開", 13:"分手擂台"}),
 dict(y=2027, m=1, bg="#33241d", hot="#ffd98a",
      lunar=(24, 8, "臘月"), fest={1:"元旦",6:"小寒",14:"日記情人節",15:"臘八節",20:"大寒",21:"擁抱日",23:"尾牙"}, off=[1], ev={}),
 dict(y=2027, m=2, bg="#421d2e", hot="#ffb3bd",
      lunar=(25, 6, "正月"), fest={4:"立春",5:"除夕",6:"春節",7:"春節",8:"春節",9:"補假",10:"補假",14:"情人節",19:"雨水",20:"元宵節",28:"和平紀念日"}, off=[5,6,7,8,9,10,28], ev={}),
]

def lunar(mo, d):
    start, nd, name = mo["lunar"]
    if d < nd: return LN[start + d - 2]
    return name if d == nd else LN[d - nd]

def button(sign, to, hot):
    """鴨答會在連結後面自動加字，外層固定大小＋overflow:hidden，按鈕才不會被撐開"""
    box = "width:44px;height:44px;border-radius:50%;overflow:hidden;font:34px/38px Arial,sans-serif;text-align:center;"
    if not to:
        return f'<div style="{box}opacity:.25">{sign}</div>'
    name = f'{"上" if sign == "‹" else "下"}個月，{to["m"]} 月'
    return (f'<div style="{box}background:{hot}">'
            f'<a href="#user-content-m{to["m"]}" aria-label="{name}" style="display:block;height:44px;color:#1b2530;text-decoration:none">{sign}</a></div>')

def month(k):
    mo = MONTHS[k]
    g = "grid-area:1/1;display:grid;grid-template-columns:repeat(7,minmax(0,1fr));"
    wks = calendar.Calendar(6).monthdayscalendar(mo["y"], mo["m"])
    row = 396 // len(wks)          # 5 週和 6 週的月份一樣高
    lead, days = wks[0].index(1), calendar.monthrange(mo["y"], mo["m"])[1]
    a = b = c = ""
    for d in range(1, days + 1):
        i, w = (lead + d - 1) % 7, (lead + d - 1) // 7
        st = [f"grid-column:{lead+1}"] if d == 1 and lead else []
        col = SUN if i == 0 or d in mo["off"] else SAT if i == 6 else ""
        sa = ";".join(st + ([f"color:{col}"] if col else []))
        a += f'<div style="{sa}">{d}</div>' if sa else f"<div>{d}</div>"
        f = mo["fest"].get(d)
        sb = ";".join(st + ([f'color:{SUN if d in mo["off"] else mo["hot"]}'] if f else []))
        t = f or lunar(mo, d)
        b += f'<div style="{sb}">{t}</div>' if sb else f"<div>{t}</div>"
        at = f"grid-area:{w+1}/{i+1};margin:0 auto 5px;min-width:38px;border-radius:4px;"
        if d in mo["ev"]:
            c += f'<div style="{at}background:{mo["hot"]};color:#1b2530;padding:0 clamp(1px,1vw,10px)">{mo["ev"][d]}</div>'
        elif i == 1:
            c += f'<div style="{at}box-shadow:inset 0 0 0 1px {mo["hot"]}">{SPELL}</div>'
    rows = f"grid-auto-rows:{row}px;"
    prev = MONTHS[k - 1] if k else None
    nxt = MONTHS[k + 1] if k + 1 < len(MONTHS) else None
    # 錨點放兩層：平台會把 id 加上 user-content- 前綴時，外層剛好對得上；不加前綴時對到內層
    return (f'<div id="m{mo["m"]}" style="position:relative;flex:0 0 100%;box-sizing:border-box;scroll-snap-align:start;scroll-snap-stop:always;scroll-margin-top:{JUMP};'
            f'padding:10px 12px 6px;background:{mo["bg"]}">'
            f'<div id="user-content-m{mo["m"]}" style="position:absolute;inset:0;scroll-margin-top:{JUMP};pointer-events:none"></div>'
            f'<div style="box-sizing:border-box;position:relative;max-width:1000px;margin:0 auto;text-align:center">'
            f'<div style="display:flex;justify-content:space-between;align-items:center;padding-bottom:4px">{button("‹", prev, mo["hot"])}'
            f'<div style="font:600 26px/1.2 {N2}">{mo["m"]} 月 <span style="font:italic 18px {N1};color:{SUB}">{mo["y"]}</span></div>{button("›", nxt, mo["hot"])}</div>'
            f'<div style="display:grid;background:repeating-linear-gradient({LINE} 0 1px,transparent 1px {row}px) 0 24px no-repeat">'
            f'<div style="{g}font-size:11px;line-height:20px;height:24px;color:{SUB}">' + "".join(f"<div>{x}</div>" for x in "日一二三四五六") + "</div>"
            f'<div style="{g}{rows}padding-top:32px;margin-bottom:-8px;font:italic 18px/19px {N1}">{a}</div>'
            f'<div style="{g}{rows}padding-top:54px;margin-bottom:-30px;font-size:clamp(9px,max(1.5vw,min(2.8vw,10px)),12px);line-height:12px;white-space:nowrap;color:{SUB}">{b}</div>'
            f'<div style="{g}grid-template-rows:repeat({len(wks)},{row}px);padding-top:24px;align-items:end;font-size:clamp(9.5px,1.5vw,12px);line-height:15px;white-space:nowrap">{c}</div></div></div></div>')

def build(img, pos, alt):
    a = 'style="color:#fff"'
    # 左下角的字：靠下對齊，鴨答在連結後面加字時會往上長高，不會蓋到月曆
    card = (f'<div style="position:absolute;left:2%;bottom:3%;box-sizing:border-box;width:39%;min-width:164px;padding:clamp(8px,2vw,18px) clamp(10px,2.4vw,22px);border-radius:12px;background:rgba(13,24,36,.66);-webkit-backdrop-filter:blur(5px);backdrop-filter:blur(5px)">'
            f'<div style="font:600 clamp(24px,5.4vw,46px)/1.25 {N2};letter-spacing:.08em">菜園宇宙</div>'
            '<div style="display:flex;align-items:center;gap:8px;font-size:clamp(12px,2.2vw,18px);line-height:1.5;padding:2px 0 clamp(4px,1.2vw,12px)"><span style="background:#f5b06c;color:#1b2530;font-weight:700;border-radius:4px;padding:0 .45em">鴨答</span>平行搬運</div>'
            f'<div style="display:flex;flex-wrap:wrap;gap:2px 12px;font-size:clamp(12px,1.8vw,15px);line-height:1.8"><a href="https://kimmchii.net" {a}>官方網站</a><a href="https://www.threads.com/@kimmchii.obg" {a}>Threads</a><a href="https://discord.gg/2vAfyc8fkt" {a}>Discord</a></div></div>')
    return f'''<div style="overflow:hidden;border-radius:14px;background:#0f1a25;color:#fff;font-family:'PingFang TC','Noto Sans TC','Microsoft JhengHei',sans-serif">
<div style="position:relative;aspect-ratio:4/3;width:100%;max-height:600px"><img src="{BASE}{img}" alt="{alt}" style="display:block;width:100%;height:100%;margin:0;object-fit:cover;object-position:{pos}">{card}</div>
<div style="position:relative;display:flex;overflow-x:auto;overflow-y:hidden;scroll-snap-type:x mandatory;scroll-behavior:smooth;scrollbar-width:none">{"".join(month(k) for k in range(len(MONTHS)))}</div>
</div>'''

for img, pos, alt, tail in PICS:
    html = build(img, pos, alt)
    (HERE / f"鴨答{tail}.html").write_text(html, encoding="utf-8")
    (HERE / f"預覽{tail}.html").write_text('<!doctype html><html lang="zh-Hant"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>鴨答創作者月曆預覽</title><body style="margin:0">'
        + html.replace(BASE, "../../images/cal/") + "</body></html>", encoding="utf-8")
    print(img, len(html), "字元")
