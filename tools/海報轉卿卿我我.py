#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把角色的宣傳海報轉成可以貼進卿卿我我 App 的 HTML。

海報是網站頁面：可以用 JavaScript、可以連共用 CSS、沒有字數上限。
卿卿我我這三樣都不行。這支腳本把差異處理掉，產出 characters/<角色>/卿卿我我.html。

用法：
    python tools/海報轉卿卿我我.py                # 全部跑一遍（已經有檔案的會跳過）
    python tools/海報轉卿卿我我.py 祁楝深 翡凌鋝     # 只跑指定角色
    python tools/海報轉卿卿我我.py --dry           # 只看結果，不寫檔
    python tools/海報轉卿卿我我.py --force 尚川     # 覆蓋已經存在的

自動處理：
  1. 圖片相對路徑           → https://kimmchii.net/... 的完整網址
  2. <script>              → 拿掉（App 會過濾，留著只佔字數）
  3. 外部樣式表 <link>      → 拿掉；共用的 assets/poster.css 去掉註解後改成內嵌
  4. @property             → 拿掉（App 不支援，syntax 裡的 < 還會讓整段樣式消失）
  5. SVG <use>             → 展開成行內圖形（App 不支援 use，但吃行內 SVG）
  6. 頁內錨點 <a href="#">  → 純文字（App 裡點了沒反應）
  7. <button>、on… 事件屬性 → 改成 <div>、拿掉
  8. data-reveal 和 .js 規則 → 拿掉（沒有 JavaScript 就不會作用）
  9. HTML 註解              → 拿掉

檢查沒過的不會寫出檔案，會列出原因。字數超過 50,000 的要自己砍內容，
腳本不會替你決定刪哪一段。
"""
import argparse
import pathlib
import re
import sys
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://kimmchii.net"
LIMIT = 50_000
WARN_AT = 45_000


def abs_url(role, rel):
    """images/城堡.webp              → https://kimmchii.net/characters/<角色>/images/城堡.webp
       ../May%20Rock/images/1.jpg → https://kimmchii.net/characters/May%20Rock/images/1.jpg

       海報裡借用別的角色的圖時會寫成 ../，要照資料夾結構往上退一層；
       路徑本來就編碼過的（空白寫成 %20）先解碼，不然會被編成 %2520。"""
    parts = ["characters", role]
    for p in urllib.parse.unquote(rel).split("/"):
        if p in ("", "."):
            continue
        if p == "..":
            if parts:
                parts.pop()
        else:
            parts.append(p)
    return BASE + "/" + "/".join(urllib.parse.quote(p) for p in parts)


def block_end(s, start, tag):
    """從 start（開始標籤的 < 位置）找到對應結束標籤的結尾位置，會算巢狀"""
    pat = re.compile(r"<(/?)" + tag + r"\b[^>]*?(/?)>")
    depth, i = 0, start
    while True:
        m = pat.search(s, i)
        if not m:
            return len(s)
        if m.group(1):
            depth -= 1
            if depth <= 0:
                return m.end()
        elif not m.group(2):
            depth += 1
        i = m.end()


def strip_css(css):
    """拿掉註解、@property，和永遠命中不到的 .js 規則"""
    notes, dropped, used = [], 0, set()
    n = len(re.findall(r"/\*.*?\*/", css, flags=re.S))
    if n:
        # 註解裡只要出現 <（poster.css 的說明就寫了 <style>），整段樣式會被 App 拿掉
        css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
        css = re.sub(r"(?m)^[ \t]*\n", "", css)
        notes.append("拿掉 %d 段註解" % n)
    while True:
        m = re.search(r"@property\s+(--[\w-]+)\s*\{", css)
        if not m:
            break
        depth, j = 1, m.end()
        while j < len(css) and depth:
            depth += (css[j] == "{") - (css[j] == "}")
            j += 1
        used.add(m.group(1))
        css = css[:m.start()] + css[j:]
        dropped += 1
    if dropped:
        still = sorted(v for v in used if v in css)
        notes.append("拿掉 %d 個 @property%s" % (
            dropped,
            "；%s 其他地方還在用，那段動畫在 App 裡不會動" % "、".join(still) if still else ""))
    before = css
    css = re.sub(r"(?m)^[^\n{}]*\.js\b[^\n{}]*\{[^}]*\}\s*", "", css)
    if css != before:
        notes.append("拿掉用不到的 .js 規則")
    return css, notes


SHAPES = ("path", "circle", "ellipse", "rect", "line", "polyline", "polygon", "text")


def expand_use(t):
    """<use href="#id"> 換成被參照的圖形本體"""
    defs = {}          # id → (kind, 內容, viewBox)  kind: wrap=容器 / clone=圖形本身
    # 容器型：<symbol> 和 <g>，展開的是裡面的內容
    for tag in ("symbol", "g"):
        for m in re.finditer("<" + tag + r"\b[^>]*\bid=\"([^\"]+)\"[^>]*>", t):
            end = block_end(t, m.start(), tag)
            vb = re.search(r"viewBox=\"([^\"]+)\"", m.group(0))
            defs.setdefault(m.group(1),
                            ("wrap", t[m.end():end - (len(tag) + 3)],
                             vb.group(1) if vb else None))
    # 圖形型：<path id> 這種，展開的是圖形自己（去掉 id，免得重複）
    for tag in SHAPES:
        for m in re.finditer("<" + tag + r"\b[^>]*\bid=\"([^\"]+)\"[^>]*?/?>", t):
            clone = re.sub(r"\s*\bid=\"[^\"]*\"", "", m.group(0))
            defs.setdefault(m.group(1), ("clone", clone, None))
    if not defs:
        return t, 0
    total, used = 0, set()
    for _ in range(4):                       # 被參照的圖形裡還有 use 就再跑一輪
        hits = [0]

        def sub(m):
            whole, attrs = m.group(0), m.group(1)
            ref = re.search(r"(?:xlink:)?href=\"#([^\"]+)\"", whole)
            if not ref or ref.group(1) not in defs:
                return whole
            kind, inner, vb = defs[ref.group(1)]
            used.add(ref.group(1))
            keep = re.sub(r"\s*(?:xlink:)?href=\"[^\"]*\"", "", attrs).strip()
            keep = " " + keep if keep else ""
            hits[0] += 1
            if vb:        # symbol 有 viewBox，要用巢狀 <svg> 才對得上比例
                return "<svg viewBox=\"%s\"%s>%s</svg>" % (vb, keep, inner)
            return "<g%s>%s</g>" % (keep, inner)

        t = re.sub(r"<use\b([^>]*?)/?>(?:</use>)?", sub, t)
        total += hits[0]
        if not hits[0]:
            break
    # <symbol> 本來就不會自己畫出來，展開完可以刪；
    # <g>、<path> 這些放在 <defs> 外面是看得到的，不能動。
    for rid in used:
        m = re.search(r"<symbol\b[^>]*\bid=\"" + re.escape(rid) + r"\"[^>]*>", t)
        if m:
            t = t[:m.start()] + t[block_end(t, m.start(), "symbol"):]
    return re.sub(r"<defs>\s*</defs>", "", t), total


def minify_css(css):
    """壓掉 CSS 的註解和多餘空白。只在字數快爆的時候才用，
       平常留著原本的縮排比較好讀。"""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s*([{};:,>~])\s*", r"\1", css)
    css = re.sub(r";\}", "}", css)
    return re.sub(r"\s+", " ", css).strip()


def shrink(t):
    """把頁面裡所有 <style> 的內容壓縮，回傳新內容和省下的字數"""
    before = len(t)
    t = re.sub(r"<style>(.*?)</style>",
               lambda m: "<style>%s</style>" % minify_css(m.group(1)), t, flags=re.S)
    return t, before - len(t)


def convert(role, poster):
    t = poster.read_text(encoding="utf-8")
    notes = []

    n = len(re.findall(r"<!--.*?-->", t, re.S))
    t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    if n:
        notes.append("註解 %d 段" % n)

    n = len(re.findall(r"<script\b", t))
    t = re.sub(r"<script\b[^>]*>.*?</script>", "", t, flags=re.S)
    t = re.sub(r"<script\b[^>]*/?>", "", t)
    if n:
        notes.append("<script> %d 個" % n)

    if "assets/poster.css" in t:
        shared, sn = strip_css((ROOT / "assets" / "poster.css").read_text(encoding="utf-8"))
        notes += ["共用 CSS：" + x for x in sn]
        t = re.sub(r"<link[^>]*assets/poster\.css[^>]*>",
                   "<style>\n%s\n</style>" % shared.strip(), t, count=1)
        notes.append("內嵌 poster.css")
    n = len(re.findall(r"<link[^>]*stylesheet[^>]*>", t))
    t = re.sub(r"<link[^>]*stylesheet[^>]*>\s*", "", t)
    if n:
        notes.append("外部樣式表 <link> %d 個（字型退回系統字體）" % n)

    def clean(m):
        css, sn = strip_css(m.group(1))
        notes.extend(sn)
        return "<style>%s</style>" % css
    t = re.sub(r"<style>(.*?)</style>", clean, t, flags=re.S)

    t, k = expand_use(t)
    if k:
        notes.append("展開 %d 個 SVG <use>" % k)

    # <video> App 不支援。前面緊接著 <img class="still"> 的才拿掉——那是作者
    # 自己準備的靜態替代圖（原本的 JS 在 prefers-reduced-motion 時也是直接移除影片）。
    # 沒有墊底圖的不動，留給檢查擋下來，免得畫面破一個洞。
    n = len(re.findall(r"<video\b", t))
    t2 = re.sub(r"(<img\b[^>]*\bclass=\"[^\"]*\bstill\b[^\"]*\"[^>]*>\s*)<video\b.*?</video>\s*",
                r"\1", t, flags=re.S)
    k = n - len(re.findall(r"<video\b", t2))
    if k:
        t = t2
        notes.append("拿掉 %d 個 <video>（底下本來就有靜態圖）" % k)

    # 只拿掉 href，標籤留著。換成 <span> 會丟掉 .chart a { display:grid } 這類
    # 針對標籤名寫的規則，版面就垮了（實測彼西多斯少了 107px）。
    n = len(re.findall(r"<a\b[^>]*href=\"#[^\"]*\"", t))
    if n:
        t = re.sub(r"(<a\b[^>]*?)\s*href=\"#[^\"]*\"", r"\1", t)
        notes.append("頁內錨點 %d 個拿掉 href" % n)

    # <button> 不自動換成別的標籤：頁面的 CSS 常常寫 .xxx div 這種選擇器，
    # 換了標籤會被別的規則命中（實測覡的按鈕換成 div 之後變成 display:none，字整個不見）。
    # 而且按鈕本來就靠 JavaScript 運作，App 裡沒有 JS，要怎麼處理得由人決定。

    n = len(re.findall(r"\son[a-z]+\s*=\s*\"[^\"]*\"", t))
    if n:
        t = re.sub(r"\son[a-z]+\s*=\s*\"[^\"]*\"", "", t)
        notes.append("on… 事件屬性 %d 個" % n)

    # position:fixed 在 App 裡不會固定在螢幕上，會跟著內容捲；sticky 是可用的
    n = len(re.findall(r"position\s*:\s*fixed", t, re.I))
    if n:
        def to_sticky(m):
            """整段宣告一起看：只靠 right 定位、又沒給寬度的，回到文件流會變成整行寬，
               所以補上 max-content 和 margin-left:auto，維持原本靠右的小方塊"""
            inner = m.group(0)[1:-1]        # 去掉前後的大括號再動，不然會補到規則外面
            inner = re.sub(r"position(\s*):(\s*)fixed", r"position\1:\2sticky", inner, flags=re.I)
            has = lambda p: re.search(r"(?:^|[;{\s])" + p + r"\s*:", inner, re.I)
            if has("right") and not has("left") and not has("width"):
                inner = inner.rstrip().rstrip(";") + ";width:max-content;margin-left:auto;"
            return "{" + inner + "}"
        t = re.sub(r"\{[^{}]*position\s*:\s*fixed[^{}]*\}", to_sticky, t, flags=re.I)
        t = re.sub(r"position(\s*):(\s*)fixed", r"position\1:\2sticky", t, flags=re.I)  # 行內樣式
        notes.append("position:fixed %d 處改成 sticky" % n)

    n = len(re.findall(r"\sdata-reveal(?:=\"[^\"]*\")?", t))
    t = re.sub(r"\sdata-reveal(?:=\"[^\"]*\")?", "", t)
    if n:
        notes.append("data-reveal %d 個" % n)

    cnt = [0]

    def fix_src(m):
        cnt[0] += 1
        return "%s=\"%s\"" % (m.group(1), abs_url(role, m.group(2)))
    t = re.sub(r"\b(src|href|poster)=\"((?!https?:|data:|#|mailto:)[^\"]*?"
               r"\.(?:jpg|jpeg|png|webp|gif|svg|mp4|webm|mp3|m4a))\"", fix_src, t, flags=re.I)

    def fix_url(m):
        cnt[0] += 1
        return "url(%s)" % abs_url(role, m.group(1))
    # 一定要認副檔名才改。SVG 內部參照寫成 url(%23id)（%23 就是 #），
    # 沒有這條會被當成檔案路徑改掉，濾鏡和漸層就壞了。
    t = re.sub(r"url\((?![\"']?(?:https?:|data:|#|%23))[\"']?"
               r"([^)\"']+?\.(?:jpg|jpeg|png|webp|gif|svg))[\"']?\)", fix_url, t, flags=re.I)
    if cnt[0]:
        notes.append("%d 個資源改完整網址" % cnt[0])

    # 樣式套用前先有底色，App 裡才不會閃一下白的
    # 取最後一個：共用 poster.css 的預設在前，海報自己改的 :root 在後
    bg = re.findall(r"--bg:\s*(#[0-9a-fA-F]{3,8})", t)
    if bg and "<body>" in t:
        t = t.replace("<body>", '<body style="margin:0;background:%s">' % bg[-1], 1)
        notes.append("body 補上底色")

    t = re.sub(r"\n{3,}", "\n\n", t).strip() + "\n"
    if len(t) > WARN_AT:          # 快撞上限才壓 CSS，不然留著縮排好讀
        t, saved = shrink(t)
        if saved:
            notes.append("壓縮 CSS，省 %s 字元" % format(saved, ","))
    return t, notes


def check(t):
    bad = []
    if len(t) > LIMIT:
        bad.append("超過 %s 字元（%s），貼不進去" % (format(LIMIT, ","), format(len(t), ",")))
    for css in re.findall(r"<style>(.*?)</style>", t, re.S):
        m = re.search(r"<[A-Za-z0-9_/!]", css)
        if m:
            bad.append("<style> 裡還有 <（…%s…），整段樣式會被拿掉"
                       % css[max(0, m.start() - 18):m.start() + 12].replace("\n", " "))
    if re.search(r"position\s*:\s*fixed", t, re.I):
        bad.append("有 position:fixed，App 裡不會固定在螢幕上，要改 sticky 或絕對定位")
    for pat, msg in [(r"<video\b", "<video>（App 不支援，要換成圖片或 GIF）"),
                     (r"<audio\b", "<audio>（App 不支援）"),
                     (r"<use\b", "SVG <use>（展開失敗）"), (r"<script\b", "<script>"),
                     (r"\son[a-z]+\s*=", "on… 事件屬性"), (r"<iframe\b", "<iframe>"),
                     (r"<button\b", "<button>"), (r"<form\b", "<form>"),
                     (r"<textarea\b", "<textarea>"), (r"<select\b", "<select>"),
                     (r"@property\b", "@property"),
                     (r"<a\b[^>]*href=\"#", "頁內錨點連結"),
                     (r"(?:src|href)=\"(?!https?:|data:|#|mailto:)[^\"]+"
                      r"\.(?:jpg|jpeg|png|webp|gif|svg|css|js)\"", "相對路徑資源")]:
        if re.search(pat, t, re.I):
            bad.append("還有 " + msg)
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("roles", nargs="*", help="角色名；不給就是全部")
    ap.add_argument("--dry", action="store_true", help="只看結果，不寫檔")
    ap.add_argument("--force", action="store_true", help="覆蓋已經存在的卿卿我我.html")
    a = ap.parse_args()

    targets = [d for d in sorted((ROOT / "characters").iterdir())
               if d.is_dir() and (d / "海報.html").exists()
               and (not a.roles or d.name in a.roles)]
    if a.roles and len(targets) != len(a.roles):
        print("找不到這些角色的海報：%s"
              % "、".join(sorted(set(a.roles) - {d.name for d in targets})), file=sys.stderr)
        return 1

    wrote = skipped = blocked = 0
    for d in targets:
        out = d / "卿卿我我.html"
        if out.exists() and not a.force:
            print("·  %-20s 已經有了，跳過（要覆蓋加 --force）" % d.name)
            skipped += 1
            continue
        t, notes = convert(d.name, d / "海報.html")
        bad = check(t)
        print("%s %-20s %8s 字元  %s"
              % ("x " if bad else ("~ " if len(t) > WARN_AT else "   "),
                 d.name, format(len(t), ","), "／".join(notes)))
        for b in bad:
            print("       x %s" % b)
        if bad:
            print("       → 沒寫出檔案，這份要手動處理")
            blocked += 1
            continue
        if not a.dry:
            out.write_text(t, encoding="utf-8", newline="")
        wrote += 1

    print("\n寫出 %d 份%s／跳過 %d 份／要手動處理 %d 份"
          % (wrote, "（--dry，其實沒寫）" if a.dry else "", skipped, blocked))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
