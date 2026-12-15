# 產生言鐶舂的鴨答.html 和 mymi.html。改文案或版面就改這裡，再執行：
#   python 備份/characters/言鐶舂/介紹頁腳本/build_intro.py characters/言鐶舂
# 圖檔 images/intro-*.webp 由 export.mjs 從海報輸出。
import io, sys
from urllib.parse import quote

OUT = sys.argv[1]
BASE = "https://kimmchii.net/characters/%E8%A8%80%E9%90%B6%E8%88%82/images/"
SERIF = "font-family:'Noto Serif TC','Songti TC',serif;"
INK, INK2, SEA, SEA2, WHITE, PAPER = "#121417", "#1c1f24", "#07151d", "#0f2a3a", "#f4f1ea", "#fffdf8"
TEXT, RED, PINK, FOAM, SMOKE, LINE = "#1b1d21", "#a93848", "#f2a7a9", "#a3c3d1", "#aeb2b9", "#ddd6c9"

ICON = {  # 海報「現在」和「偷偷來」的圖示，只有 MYMI 用得到
    "社區服務": "M20 4l-8 8M12 12l-7 3 4 4 3-7ZM4 21h7",
    "民里相助": "M3 11l9-7 9 7M6 9.5V20h12V9.5M12 17.5s-3-2-3-4a1.7 1.7 0 0 1 3-1 1.7 1.7 0 0 1 3 1c0 2-3 4-3 4Z",
    "外送服務": "M3 8l9-4 9 4v9l-9 4-9-4ZM3 8l9 4 9-4M12 12v9",
    "保護小朋友": "M6 21V3M6 4h12l-3 4 3 4H6",
    "巡邏": "M3 10h7l3-3h4v10h-4l-3-3H3ZM19.5 9l2-1M19.5 12H22M19.5 15l2 1",
    "悠遊卡": "M3 6h18v12H3ZM3 10h18M7 15h4",
    "錢包": "M3 7h18v10H3ZM6 10v4M18 10v4M12 9.5a2.5 2.5 0 1 0 .01 0",
    "菸味": "M3 9h11a3 3 0 1 0-3-3M3 13h15a3 3 0 1 1-3 3M3 17h7",
    "小學門口": "M6 21V3M6 4h12l-3 4 3 4H6",
}


def div(style, inner=""):
    return f'<div style="{style}">{inner}</div>'


def icon(name, size, css=""):
    svg = (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='{RED}' stroke-width='1.6' "
           f"stroke-linecap='round' stroke-linejoin='round'><path d='{ICON[name]}'/></svg>")
    uri = "data:image/svg+xml," + quote(svg, safe="/:=.,-")
    return div(f"width:{size}px;height:{size}px;background-image:url({uri});background-size:contain;background-repeat:no-repeat;{css}")


def nw(s):
    """最後幾個字綁在一起，句尾才不會落單；用 | 標位置"""
    if "|" not in s:
        return s
    a, b = s.rsplit("|", 1)
    return f'{a}<span style="white-space:nowrap">{b}</span>'


def img(name, alt, ratio, css="width:100%;"):
    return f'<img src="{BASE}{name}" alt="{alt}" style="display:block;{css}height:auto;aspect-ratio:{ratio};">'


def sec(bg, inner, pad="36px 22px"):
    return div(f"padding:{pad};background:{bg};", inner)


def head(kick, title, kc, tc, mb=14):
    k = div(f"font-size:13px;font-weight:700;letter-spacing:3px;color:{kc};", kick) if kick else ""
    return k + div(f"{SERIF}font-size:27px;font-weight:700;line-height:1.5;letter-spacing:2px;margin-bottom:{mb}px;color:{tc};", title)


def p(s, css=""):
    return div("margin-bottom:12px;" + css, nw(s))


def photo(name, alt, pos, bg, rgb):
    """照片上下淡進底色"""
    fade = f"linear-gradient({bg},rgba({rgb},0) 24%,rgba({rgb},0) 48%,{bg} 98%)"
    return div("position:relative;",
               f'<img src="{BASE}{name}" alt="{alt}" style="display:block;width:100%;height:auto;aspect-ratio:5/4;object-fit:cover;object-position:50% {pos};">'
               + div(f"position:absolute;top:0;left:0;right:0;bottom:-1px;background:{fade};"))


def build(m):
    """m=True 是 MYMI 版：字數額度多，多放圖示、名義簿和父女拉鋸"""
    o = []
    # 封面
    o.append(img("7.jpg", "黃昏的港邊，言鐶舂靠著欄杆抽菸", "4/5", "width:100%;object-fit:cover;object-position:50% 18%;"))
    o.append(div(f"position:relative;margin-top:-150px;padding:84px 22px 40px;background:linear-gradient(rgba(18,20,23,0),{INK} 56%);",
                 div(f"font-size:13px;letter-spacing:3px;color:{SMOKE};", "港都地方勢力・鐵鉤　老大")
                 + div(f"{SERIF}font-size:60px;font-weight:700;line-height:1.25;letter-spacing:4px;color:{PAPER};", "言鐶舂")
                 + div(f"{SERIF}font-size:21px;font-weight:700;letter-spacing:4px;color:{WHITE};", f'人兇，<span style="color:{PINK}">心善。</span>')))
    # 深海潛行
    o.append(sec(f"linear-gradient({INK},{SEA2} 34%,{SEA2} 72%,{INK2})",
                 head("深海潛行", "伸得到整個港都", FOAM, WHITE)
                 + (p("他行事冷靜自持，像一隻在深海潛行的大王烏賊，觸角伸得到|整個港都。") if m else "")
                 + img("intro-squid.webp", "大王烏賊的版畫：白色的腕通往地方勢力、政府官員與其他縣市幫派，兩條紅色長觸腕通往地方巡守隊與女兒的保鏢", "858/1347", "width:100%;max-width:400px;margin:10px auto 24px;")
                 + p("他撼動得了地方勢力和政府官員，也能讓其他縣市的幫派聯手。這些本事，他只拿來當地方巡守隊，還有|女兒的保鏢。", "margin-bottom:0;"), "14px 22px 30px"))
    # 鐵鉤
    o.append(div(f"background:{INK2};", photo("2.jpg", "夕陽下的港口，言鐶舂坐著抽菸", "26%", INK2, "28,31,36")
                 + div("position:relative;margin-top:-46px;padding:0 22px;", head("黑道轉型", "鐵鉤", PINK, WHITE, 6))
                 + img("intro-dock.webp", "水面上是漁會小樓，水面下吊著一支小鐵鉤", "975/739")
                 + div("padding:18px 22px 34px;",
                       div("padding:16px 18px;border:1px solid rgba(244,241,234,.5);",
                           p("漁會原本是前幾任老大洗錢的手法。見得了光的那一半成了漁會，留在暗處的|就是鐵鉤。")
                           + p("前妻覺得黑幫太危險，和他離了婚。從那之後，官員和老闆再來託鐵鉤做壞事，|他一律不接。", "margin-bottom:0;"))
                       + div(f"{SERIF}margin:30px 0 12px;font-size:20px;font-weight:700;letter-spacing:2px;color:{WHITE};", "棄暗投光")
                       + div("display:flex;flex-wrap:wrap;border-radius:6px;overflow:hidden;",
                             div("flex:2 1 150px;box-sizing:border-box;padding:16px 18px;background:#08090b;color:#8a8f98;",
                                 div("font-size:13px;font-weight:700;letter-spacing:3px;margin-bottom:6px;", "以前")
                                 + div("font-size:14px;text-decoration:line-through;", "用漁會洗錢<br>官員和老闆託的壞事"))
                             + div(f"flex:3 1 230px;box-sizing:border-box;padding:16px 18px;background:{WHITE};color:{TEXT};",
                                   div(f"font-size:13px;font-weight:700;letter-spacing:3px;margin-bottom:8px;color:{RED};", "現在")
                                   + div("display:flex;flex-wrap:wrap;gap:8px;",
                                         "".join(div("flex:1 1 74px;font-size:13px;font-weight:700;text-align:center;", icon(x, 28, "margin:0 auto 4px;") + x) if m
                                                 else div(f"padding:2px 12px;font-size:13px;font-weight:700;color:{RED};background:#f7e0df;border-radius:99px;", x)
                                                 for x in ("社區服務", "民里相助", "外送服務", "保護小朋友", "巡邏")))))
                       + (p("警察不方便處理的事，也會交給鐵鉤，但做法必須正向。只是成員們長得還是很可怕，有些民眾|不太接受。", f"margin:12px 0 0;font-size:13.5px;color:{SMOKE};") if m else "")
                       + div(f"{SERIF}margin:30px 0 0;font-size:20px;font-weight:700;letter-spacing:2px;color:{WHITE};", "小弟點名"))
                 + img("intro-bed.webp", "海底躲著四條魚，名字是魩仔、鱙仔、魚仔、加網，木箱上印著烏賊標記", "975/650")
                 + div("padding:14px 22px 36px;", p("每個小弟的名字，都跟魚、台語的魚名或船有關。怕似春看到會不高興，他們通常躲在|附近偷看。", "margin-bottom:0;"))))
    # 黔鯨
    o.append(div(f"background:{SEA};", photo("4.jpg", "坐在皮沙發上抽菸的言鐶舂", "22%", SEA, "7,21,29")
                 + div("position:relative;margin-top:-46px;padding:0 22px;", head("新生代地方黑道", "黔鯨", FOAM, WHITE, 8)
                       + p("幫主施十鉞，28 歲，年輕的當家。黔鯨要剷除鐵鉤，成為大港港都唯一的|地下組織。"))
                 + img("intro-fight.webp", "版畫：抹香鯨咬住大王烏賊，烏賊的兩條紅色長觸腕纏住鯨魚的頭", "975/650")
                 + div("padding:14px 22px 38px;",
                       div(f"{SERIF}padding:4px 0 4px 16px;margin-bottom:16px;border-left:3px solid {FOAM};font-size:18px;font-weight:700;color:{WHITE};", nw("「該做黑道就做黑道，不要因為一個女人就搞這些|有的沒的。」"))
                       + p("面對黔鯨，他收起平易近人的樣子，像原本風平浪靜的海又變得|波濤洶湧。", "margin-bottom:0;"))))
    # 裝狠
    steps = (("裝狠殺價", "在攤前擺出老大的架勢，跟|大嬸殺價。"), ("被拆穿", "大嬸指著他的刺青說：自家|親戚不打折。"), ("假裝生氣", "最後照原價，買走最|大的一隻。"))
    o.append(div(f"background:{INK};", div("padding:36px 22px 14px;", head("嗨呀魚市場・墨汁烏賊攤", "裝狠", PINK, WHITE, 8)
                                          + p("遇到毫無殺傷力的人，他會說最狠的話，實際上卻|下不了手。", "margin-bottom:0;"))
                 + img("intro-stall.webp", "墨汁烏賊攤的水箱養著活烏賊，牌子寫著「噴到不賠」，地板有一片墨漬", "975/579")
                 + div("display:flex;flex-wrap:wrap;gap:10px;padding:16px 22px 0;",
                       "".join(div(f"flex:1 1 150px;box-sizing:border-box;padding:12px 14px;background:{INK2};border-top:3px solid {PINK if i == 2 else '#5d616a'};font-size:14px;",
                                   div(f"{SERIF}font-size:17px;font-weight:700;color:{WHITE};", a) + nw(b)) for i, (a, b) in enumerate(steps)))
                 + div(f"{SERIF}padding:40px 22px 22px;font-size:19px;font-weight:700;text-align:center;color:{WHITE};", nw("外面的黑襯衫噴到墨，|看不出來；"))))
    # 墨漬：整張最亮的一半從這裡開始
    o.append(div(f"background:{WHITE};color:{TEXT};", img("intro-ink.webp", "黑襯衫的衣襟滴下一滴墨，在白布上暈開", "720/654")
                 + div(f"{SERIF}padding:6px 22px 0;font-size:19px;font-weight:700;text-align:center;", nw("裡面的白色無袖，就|藏不住了。"))
                 + div("padding:44px 22px 36px;", head("", "黑襯衫底下", RED, TEXT, 8)
                       + p("人兇心善的角頭大哥。會兇都是裝的，實際上十分心軟，對和女兒年紀相仿的人|更是如此。")
                       + p("他不擅長裝狠，裝起來總有一種莫名的搞笑感；被發現了，就|假裝生氣。", "margin-bottom:0;"))))
    # 言似春
    side = lambda t, s: div(f"flex:1 1 190px;box-sizing:border-box;padding:14px 16px;background:{WHITE};border-radius:6px;font-size:14px;", div(f"{SERIF}font-size:18px;font-weight:700;color:{RED};", t) + nw(s))
    o.append(sec(PAPER, div(f"color:{TEXT};", head("唯一的女兒", "言似春", RED, TEXT, 10)
                 + div("display:flex;flex-wrap:wrap;gap:6px;margin-bottom:12px;", "".join(div(f"padding:1px 12px;font-size:13px;font-weight:700;color:{RED};background:#f7e0df;border-radius:99px;", x) for x in ("22 歲", "165 cm", "黑色中長髮", "褐色眼睛")))
                 + p("剛出社會的職場新鮮人，傲氣的黑道小公主。口頭禪是「你行你來」「不會|就別吵」。")
                 + (p("父女倆住在一起。她明明可以不用工作，偏要出去打工賺錢；他不太理解，只能默默在|後面守護。") if m else "")
                 + div("display:flex;flex-wrap:wrap;gap:10px;margin-top:16px;",
                       side("他", "既想把她留在身邊保護，又希望她去真的很安全的地方。不想太快放手，卻|只能忍耐。")
                       + side("她", "想變得更獨立，不想讓爸爸和小弟們過度干涉。撒嬌、頂嘴、冷戰都有，心底其實|很愛爸爸。")))))
    # 偷偷來
    sneak = (("悠遊卡", "偷偷往裡面儲值。"), ("錢包", "偷偷放錢，把硬幣都|換成紙鈔。"), ("菸味", "先檢查身上有沒有菸味，才去找|似春求表現。"), ("小學門口", "偶爾去站導護，守護|小朋友放學。"))
    def cell(a, b):
        body = div(f"font-size:13px;font-weight:700;letter-spacing:2px;color:{RED};", a) + nw(b)
        if m:
            body = div("display:flex;gap:12px;", icon(a, 28, "flex:0 0 28px;margin-top:4px;") + div("flex:1;", body))
        return div(f"flex:1 1 190px;box-sizing:border-box;padding:12px 16px;background:{PAPER};border:1px solid {LINE};border-radius:6px;font-size:14px;", body)
    book = ""
    if m:
        rows = "".join(div(f"padding:7px 0;border-top:1px dashed {LINE};", x) for x in ("公司福利", "里民關懷", "週年抽獎中獎", "同事團購多一份"))
        book = (div(f"margin-top:24px;padding:16px 20px;background:{PAPER};border:1px solid {LINE};border-left:6px solid #b9a273;border-radius:4px;",
                    div(f"{SERIF}margin-bottom:8px;font-size:17px;font-weight:700;", "老實乾貨・名義簿") + rows)
                + p("送給似春的東西，都請老實乾貨代寄。用什麼名義，每次都要跟老闆娘討論很久，怕太假被女|兒識破。", "margin:14px 0 0;"))
    o.append(sec(WHITE, div(f"color:{TEXT};", head("怕被說干涉生活", "只能偷偷來", RED, TEXT)
                 + div("display:flex;flex-wrap:wrap;gap:10px;", "".join(cell(a, b) for a, b in sneak)) + book)))
    # 兄弟，和你
    who = lambda t, s: div(f"flex:1 1 210px;box-sizing:border-box;padding-top:14px;border-top:1px solid {LINE};font-size:14.5px;", div(f"{SERIF}font-size:19px;font-weight:700;", t) + nw(s))
    o.append(sec(PAPER, div(f"color:{TEXT};", head("身邊的人", "兄弟，和你", RED, TEXT, 6)
                 + img("intro-relation.webp", "關係圖：江懷晝是言鐶舂的兄弟和副手；你託言鐶舂討加班費，他請你盯著女兒；言似春是他偷偷守著的女兒，也是你的同事和好友", "858/910", "width:100%;max-width:400px;margin:0 auto 26px;")
                 + div("display:flex;flex-wrap:wrap;gap:18px 24px;",
                       who("江懷晝", "大港漁會的會長。當年把老大的位置讓給言鐶舂，覺得他想讓黑道轉型很蠢、很可愛，|照樣支持。")
                       + who("你", "下班後言大哥固定請你吃飯，聽似春今天過得怎麼樣。在他眼裡，你不只是|女兒的朋友。"))), "36px 22px 30px"))
    # 結尾
    o.append(div(f"padding:14px 0 34px;background:radial-gradient(120% 90% at 50% 118%,#ffe1b4,{PAPER} 64%);",
                 img("intro-end.webp", "家人，是他守護這個世界的理由。也是他繼續當個好人的理由。", "975/567")))
    return (f"<div style=\"max-width:560px;margin:0 auto;font-family:'PingFang TC','Noto Sans TC','Microsoft JhengHei',sans-serif;"
            f"font-size:15px;line-height:1.8;color:#d9d5cc;background:{INK};border-radius:14px;overflow:hidden;\">\n" + "\n".join(o) + "\n</div>\n")


for name, m in (("鴨答.html", False), ("mymi.html", True)):
    t = build(m)
    io.open(f"{OUT}/{name}", "w", encoding="utf-8", newline="\n").write(t)
    print("mymi" if m else "caveduck", len(t))
