#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把轉換出來的卿卿我我 HTML 壓到 50,000 字元以內。

給那些海報本身就太長、光靠轉換塞不進 App 的角色用。
做法由輕到重，每一步都報字數，夠了就停：

  1. SVG 壓縮        座標四捨五入到小數一位，標籤之間的空白拿掉
  2. 去掉縮排        HTML 每行開頭的空白
  3. 共用屬性提到父層  同一張 SVG 裡重複的 fill/stroke 等等，靠繼承少寫幾十次
                      （只在每個元素算出來的值都不變時才提，見 step_hoist）
  4. 清掉用不到的 CSS  選擇器指向的 class 已經不在畫面上
  5. 拿掉裝飾用 SVG    只動 aria-hidden="true" 的，那是作者自己標成純裝飾的
                      （整張刪乾淨；別張圖還在用的漸層等定義會留下來）
  6. 收掉外框          <!doctype>、<head> 那些，<style> 搬進 body

第 5 步會少掉圖，所以放在最後，而且只在前面幾步不夠時才做。

用法：
    python tools/瘦身.py 瓊斯              # 直接改 characters/瓊斯/卿卿我我.html
    python tools/瘦身.py 瓊斯 --dry        # 只看每一步省多少
"""
import argparse
import collections
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LIMIT = 50_000
INHERIT = ("fill", "stroke", "stroke-width", "stroke-linecap", "stroke-linejoin",
           "fill-rule", "font-family", "font-size", "text-anchor")


def _round(s, nd=1):
    def f(mm):
        o = "%g" % round(float(mm.group(0)), nd)
        return o[1:] if o.startswith("0.") else ("-" + o[2:] if o.startswith("-0.") else o)
    return re.sub(r"-?\d+\.\d+", f, s)


def _svg_spans(t):
    """每一張頂層 <svg> 從開頭到對應的 </svg> 的範圍。圖裡還有小圖（<use> 展開後就是巢狀的 <svg>）
       也算在同一張裡。用「到第一個 </svg> 為止」去抓會只抓到半張，後半張就漏掉了。"""
    spans, depth, start = [], 0, 0
    for m in re.finditer(r"<(/?)svg\b[^>]*>", t):
        if m.group(1):
            if depth:
                depth -= 1
                if not depth:
                    spans.append((start, m.end()))
        elif not m.group(0).endswith("/>"):
            if not depth:
                start = m.start()
            depth += 1
    return spans


def _each_svg(t, fn):
    """把每一張頂層 svg 交給 fn 改寫"""
    for a, b in reversed(_svg_spans(t)):
        t = t[:a] + fn(t[a:b]) + t[b:]
    return t


def step_svg(t):
    def one(s):
        s = re.sub(r">\s+<", "><", s)

        def path(z):
            d = _round(z.group(2), 1)
            d = re.sub(r"\s*,\s*", " ", d)
            d = re.sub(r"\s*([A-Za-z])\s*", r"\1", d)
            return '%s="%s"' % (z.group(1), re.sub(r"\s+", " ", d).strip())
        s = re.sub(r'\b(d|points)="([^"]+)"', path, s)
        s = re.sub(r'\b(cx|cy|r|rx|ry|x|y|x1|y1|x2|y2|width|height|stroke-width|offset'
                   r'|opacity|transform)="([^"]+)"',
                   lambda z: '%s="%s"' % (z.group(1), _round(z.group(2), 1)), s)
        return s
    return _each_svg(t, one)


def step_indent(t):
    t = re.sub(r"\n[ \t]+", "\n", t)
    return re.sub(r"\n{2,}", "\n", t)


# ── 共用屬性提到父層 ─────────────────────────────────────────────
# 提屬性等於改變繼承的來源，做錯會讓圖變樣：原本沒寫 stroke 的圖形和文字，
# 會繼承到被提上去的 stroke，憑空長出外框（瓊斯、萊卡、言鐶舂都中過）。
# 所以這一步只在「保證每個元素算出來的值都不變」時才動手。

SHAPE_TAGS = {"path", "circle", "ellipse", "rect", "line", "polyline", "polygon",
              "text", "tspan", "textpath", "use"}
TEXT_TAGS = {"text", "tspan", "textpath"}
TEXT_ATTRS = {"font-family", "font-size", "text-anchor"}
VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
             "meta", "source", "track", "wbr"}
_TAG = re.compile(r"<(/?)([A-Za-z][\w:-]*)((?:\"[^\"]*\"|'[^']*'|[^>\"'])*)>")


class _Node:
    __slots__ = ("name", "start", "end", "parent", "classes", "id", "css", "in_clip", "last")


def _attr(tag, name):
    """讀標籤上的屬性值。單引號和沒加引號的也認，免得把有寫的當成沒寫。"""
    m = re.search(r"""\s%s\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'>/]+))""" % re.escape(name), tag)
    return next(g for g in m.groups() if g is not None) if m else None


def _props(decl):
    """一段宣告裡設了哪些可繼承屬性（font 簡寫算字型和字級，all 算全部）"""
    out = set()
    for d in decl.split(";"):
        p = d.split(":", 1)[0].strip().lower()
        if p == "font":
            out |= {"font-family", "font-size"}
        elif p == "all":
            out |= set(INHERIT)
        elif p in INHERIT:
            out.add(p)
    return out


def _parse(t):
    """把整份 HTML 的標籤排成樹（文件順序的清單）。只看標籤；<style> 內容和註解跳過。"""
    skip = [(m.start(1), m.end(1)) for m in re.finditer(r"<style\b[^>]*>(.*?)</style>", t, re.S)]
    skip += [(m.start(), m.end()) for m in re.finditer(r"<!--.*?-->", t, re.S)]
    nodes, stack = [], []
    for m in _TAG.finditer(t):
        if any(a <= m.start() < b for a, b in skip):
            continue
        name = m.group(2).lower()
        if m.group(1):                      # 結束標籤：往回找到同名的那一層
            for i in range(len(stack) - 1, -1, -1):
                if stack[i].name == name:
                    for n in stack[i:]:
                        n.last = len(nodes) - 1
                    del stack[i:]
                    break
            continue
        n = _Node()
        n.name, n.start, n.end = name, m.start(), m.end()
        n.parent = stack[-1] if stack else None
        tag = m.group(0)
        n.classes = set((_attr(tag, "class") or "").split())
        n.id = _attr(tag, "id")
        n.css = _props(_attr(tag, "style") or "")          # 行內樣式也會蓋過呈現屬性
        n.in_clip = bool(n.parent) and (n.parent.in_clip or n.parent.name == "clippath")
        n.last = len(nodes)
        nodes.append(n)
        if not (m.group(3).rstrip().endswith("/") or name in VOID_TAGS):
            stack.append(n)
    for n in stack:
        n.last = len(nodes) - 1
    return nodes


def _css_rules(t):
    """頁面裡會設到可繼承屬性的 CSS 規則，和動畫（@keyframes）裡會動到的屬性。
       規則 = (一截一截的選擇器, 有沒有兄弟選擇器, 設了哪些屬性)"""
    rules, animated = [], set()

    def walk(css, in_keyframes):
        for sel, inner, whole in split_rules(css):
            s = sel.strip()
            if s.startswith("@"):
                if "{" in inner:
                    walk(inner, in_keyframes or "keyframes" in s.split()[0].lower())
                continue
            props = _props(inner)
            if not props:
                continue
            if in_keyframes:
                animated.update(props)
                continue
            s = re.sub(r"/\*.*?\*/", "", s, flags=re.S)
            while re.search(r"\([^()]*\)", s):              # :not(…)、:nth-child(…) 的內容不看
                s = re.sub(r"\([^()]*\)", "", s)
            for part in s.split(","):
                part = re.sub(r"\[[^\]]*\]|::?[\w-]+", "", part).strip()
                comps = []
                for c in re.split(r"[\s>+~]+", part):
                    if not c:
                        continue
                    tag = re.match(r"\*|[A-Za-z][\w-]*", c)
                    comps.append((tag.group(0).lower() if tag else None,
                                  re.findall(r"\.([\w-]+)", c), re.findall(r"#([\w-]+)", c)))
                # 只剩偽類的選擇器（:root、:hover）拆不出東西，當成什麼元素都可能命中
                rules.append((comps or [(None, [], [])], bool(re.search(r"[+~]", part)), props))

    for css in re.findall(r"<style\b[^>]*>(.*?)</style>", t, re.S):
        walk(css, False)
    return rules, animated


def _hit(node, comp):
    tag, classes, ids = comp
    return ((tag in (None, "*") or tag == node.name)
            and all(c in node.classes for c in classes) and all(i == node.id for i in ids))


def _css_on(node, rules):
    """可能有哪些 CSS 規則在這個元素上設了可繼承屬性。寧可多算：前面幾截只要有祖先對得上就算命中，
       有兄弟選擇器的直接當成命中。多算只會少提幾個屬性，少算才會出事。"""
    out = set(node.css)
    for comps, sibling, props in rules:
        if props <= out or not _hit(node, comps[-1]):
            continue
        if not sibling:
            anc, a = [], node.parent
            while a:
                anc.append(a)
                a = a.parent
            if not all(any(_hit(x, c) for x in anc) for c in comps[:-1]):
                continue
        out |= props
    return out


def step_hoist(t):
    """同一張 SVG 裡重複出現的呈現屬性，提到 <svg> 上靠繼承，子元素就不用每個都寫。

       只在安全時才提：
       1. 這張圖裡每個用得到這個屬性的元素，都已經自己寫了，或是從有寫的 <g> 繼承到。
          只要有一個是靠預設值（沒外框、黑色填滿），提上去就會改到它，這個屬性整個不提。
          「用得到」的意思：線寬、線頭、轉角只看有外框的圖形；填色不看 <line>；字型只看文字。
       2. 沒有 CSS 規則在 <svg> 本身設這個屬性（CSS 會蓋過呈現屬性，提上去的值等於沒寫），
          動畫裡也沒有動到它。
       3. 子元素身上的屬性，只有在拿掉以後繼承到的值一模一樣時才拿掉；
          中間隔著值不一樣的 <g>，或隔著被 CSS 設過這個屬性的元素，就留著。
       另外，子元素寫的值跟它從 <g> 繼承到的本來就一樣時，不管有沒有提，都順手拿掉。"""
    nodes = _parse(t)
    rules, animated = _css_rules(t)
    tags = {}                                   # 要改的標籤：節點 → 新的標籤文字

    def cur(n):
        return tags.get(n) or t[n.start:n.end]

    for i, root in enumerate(nodes):
        if root.name != "svg" or any(a.name == "svg" for a in _ancestors(root)):
            continue
        sub = nodes[i + 1:root.last + 1]
        if not sub:
            continue
        for n in [root] + sub:
            n.css = _css_on(n, rules)
        # 哪些圖形可能有外框：外框顏色從屬性一路繼承下來；整條路上（含 <svg> 外面的 HTML 祖先）
        # 只要可能被 CSS 設過 stroke，就當作有。沒寫、也沒被 CSS 設過的，才確定是預設的「沒有外框」。
        outside = "stroke" in animated or "stroke" in root.css or any(
            "stroke" in _css_on(a, rules) for a in _ancestors(root))
        stroked, sinfo = set(), {root: (None, outside)}
        for n in sub:
            pval, pcss = sinfo[n.parent]
            own = _attr(cur(n), "stroke")
            val, css = (own if own is not None else pval), pcss or "stroke" in n.css
            sinfo[n] = (val, css)
            if css or (val is not None and val.strip().lower() != "none"):
                stroked.add(n)
        add = []
        for attr in INHERIT:
            if attr in animated:                # 動畫會動到的屬性整個不碰
                continue
            hoistable = attr not in root.css and _attr(cur(root), attr) is None
            info, cand, ok = {}, collections.Counter(), True
            for n in sub:
                p = n.parent
                if p is root:
                    ival, clean = None, True
                else:
                    pown, pival, pclean = info[p]
                    if pown is not None:
                        ival, clean = pown, attr not in p.css
                    else:
                        ival, clean = pival, pclean and attr not in p.css
                own = _attr(cur(n), attr)
                info[n] = (own, ival, clean)
                if own is None and ival is None and _uses(n, attr, stroked):
                    ok = False                  # 這個元素靠的是預設值，提上去會改到它
                if own is not None and ival is None and clean:
                    cand[own] += 1
            top = None
            if hoistable and ok and cand and cand.most_common(1)[0][1] >= 2:
                top = cand.most_common(1)[0][0]
                add.append('%s="%s"' % (attr, top))
            for n in sub:
                own, ival, clean = info[n]
                if own is not None and clean and own == (top if ival is None else ival):
                    tags[n] = re.sub(r'\s%s="%s"' % (attr, re.escape(own)), "", cur(n), count=1)
        if add:
            head = cur(root)
            tags[root] = head[:-1].rstrip() + " " + " ".join(add) + ">"

    for n in sorted(tags, key=lambda n: n.start, reverse=True):
        t = t[:n.start] + tags[n] + t[n.end:]
    return t


def _ancestors(n):
    while n.parent:
        n = n.parent
        yield n


def _uses(n, attr, stroked):
    """這個元素畫出來的樣子會不會受這個屬性影響"""
    if n.in_clip:                               # 裁切路徑只看形狀
        return False
    if attr in TEXT_ATTRS:                      # <foreignObject> 裡的 HTML 文字也會繼承字型
        return n.name in TEXT_TAGS or n.name == "foreignobject"
    if n.name not in SHAPE_TAGS:
        return False
    if attr in ("stroke-width", "stroke-linecap", "stroke-linejoin"):
        return n in stroked
    if attr == "fill":
        return n.name != "line"
    return True


def split_rules(css):
    """把 CSS 拆成一條一條（@media 這種區塊會整塊留著，裡面再拆）"""
    out, i, n = [], 0, len(css)
    while i < n:
        j = css.find("{", i)
        if j < 0:
            break
        sel = css[i:j]
        depth, k = 1, j + 1
        while k < n and depth:
            depth += (css[k] == "{") - (css[k] == "}")
            k += 1
        out.append((sel, css[j + 1:k - 1], css[i:k]))
        i = k
    return out


def step_css(t):
    body = re.sub(r"<(style|script)\b.*?</\1>", "", t, flags=re.S)
    used = {c for g in re.findall(r'class="([^"]*)"', body) for c in g.split()}
    dropped = [0]

    def dead(sel):
        """後代、兄弟選擇器要每一截都命中才會生效，
           所以只要有一個 class 不在畫面上，整條就是死的。
           （像 .js .ready .thermo，.js 是 JavaScript 加的，拿掉腳本就永遠不會有）"""
        cls = re.findall(r"\.([A-Za-z][\w-]*)", sel)
        return bool(cls) and any(c not in used for c in cls)

    def prune(css):
        keep = []
        for sel, inner, whole in split_rules(css):
            s = sel.strip()
            if s.startswith("@") and "{" in whole[len(sel):]:
                sub = prune(inner)
                if sub.strip():
                    keep.append(sel + "{" + sub + "}")
                continue
            parts = [p for p in s.split(",") if not dead(p)]
            if not parts:
                dropped[0] += 1
                continue
            keep.append(",".join(parts) + "{" + inner + "}")
        return "".join(keep)

    t = re.sub(r"<style>(.*?)</style>", lambda mm: "<style>" + prune(mm.group(1)) + "</style>",
               t, flags=re.S)
    return t, dropped[0]


_REF = re.compile(r"""url\((?:&quot;|["'])?#([^)"'&\s]+)|href=["']#([^"']+)""")


def _refs(s):
    """這段內容參照了哪些 id（url(#id) 和 href="#id" 兩種寫法）"""
    return {a or b for a, b in _REF.findall(s)}


def _take(block, ident):
    """從一張 svg 裡找出帶這個 id 的元素（連同它裡面的內容），回傳在 block 裡的範圍"""
    m = re.search(r'<([A-Za-z][\w:-]*)\b[^>]*\bid="%s"[^>]*>' % re.escape(ident), block)
    if not m:
        return None
    if m.group(0).endswith("/>"):
        return m.start(), m.end()
    depth = 0
    for z in re.finditer(r"<(/?)%s\b[^>]*>" % re.escape(m.group(1)), block[m.start():]):
        if z.group(1):
            depth -= 1
        elif not z.group(0).endswith("/>"):
            depth += 1
        if not depth:
            return m.start(), m.start() + z.end()
    return None


def step_drop_decor(t):
    """整張拿掉標成 aria-hidden="true" 的頂層 svg。

       圖裡有小圖時也要刪到最外層的 </svg>，不然後半張的圖形會散在頁面上：
       小圖變成獨立的圖示顯示出來，剩下的標籤白佔字數。

       裝飾圖裡如果放著別張圖還在用的定義（漸層、濾鏡、裁切路徑，常見的是一張看不見的
       <svg width="0" height="0"> 專門放 <defs>），那些定義要留下來，不然用到它們的圖形會變透明。
       做法是把還在用的定義收進一張看不見的小圖，其餘照刪。"""
    decor = [(a, b) for a, b in _svg_spans(t)
             if re.match(r'<svg\b[^>]*aria-hidden="true"', t[a:b])]
    if not decor:
        return t, 0
    rest, last = [], 0
    for a, b in decor:
        rest.append(t[last:a])
        last = b
    used = _refs("".join(rest) + t[last:])            # 留下來的內容參照到的 id
    keep = {a: [] for a, b in decor}                  # 裝飾圖的位置 → 要留下的元素範圍
    for _ in range(8):                                # 留下的定義可能再參照別的定義，跑到穩定為止
        grew = False
        for a, b in decor:
            blk, got = t[a:b], keep[a]
            for ident in sorted(used):
                r = _take(blk, ident)
                if not r or any(x <= r[0] and r[1] <= y for x, y in got):
                    continue
                got[:] = [g for g in got if not (r[0] <= g[0] and g[1] <= r[1])] + [r]
                used |= _refs(blk[r[0]:r[1]])
                grew = True
        if not grew:
            break
    n = 0
    for a, b in reversed(decor):
        got = sorted(keep[a])
        if got:
            blk = t[a:b]
            holder = ('<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>'
                      + "".join(blk[x:y] for x, y in got) + "</defs></svg>")
            if len(holder) >= b - a:                  # 幾乎整張都是還在用的定義，原樣留著
                continue
            t = t[:a] + holder + t[b:]
        else:
            t = t[:a] + t[b + re.match(r"\s*", t[b:]).end():]
        n += 1
    return t, n


def step_shell(t):
    """拿掉 <!doctype>、<html>、<head>：貼進 App 用不到。
       <head> 裡的 <style> 要搬進 body，不能跟著丟掉。"""
    styles = re.findall(r"<style>.*?</style>", t[:t.find("<body")] if "<body" in t else "", re.S)
    m = re.search(r"<body[^>]*>(.*)</body>", t, re.S)
    if not m:
        return t
    inner = m.group(1)
    return ("".join(styles) + inner).strip() + "\n"


def run(path, dry):
    t = pathlib.Path(path).read_text(encoding="utf-8")
    log = [("起點", len(t))]
    for name, fn in [("SVG 壓縮", step_svg), ("去縮排", step_indent), ("共用屬性提到父層", step_hoist)]:
        t = fn(t); log.append((name, len(t)))
    t, n = step_css(t); log.append(("清掉 %d 條用不到的 CSS" % n, len(t)))
    # 本來還有一步「收掉 <!doctype> 和 <head>」，只省 195 字元，
    # 卻會把 <meta charset> 一起丟掉，檔案在本機打開就變亂碼。不划算，拿掉。
    if len(t) > LIMIT:
        t, n = step_drop_decor(t); log.append(("拿掉 %d 個裝飾 SVG" % n, len(t)))
        t, n = step_css(t); log.append(("再清 %d 條 CSS" % n, len(t)))
    prev = None
    for name, size in log:
        print("  %-22s %8s%s" % (name, format(size, ","),
                                 "" if prev is None else "  （省 %s）" % format(prev - size, ",")))
        prev = size
    ok = len(t) <= LIMIT
    print("\n  %s" % ("放得進去了，還剩 %s 字元" % format(LIMIT - len(t), ",") if ok
                     else "還差 %s 字元，得自己砍內容" % format(len(t) - LIMIT, ",")))
    if ok and not dry:
        pathlib.Path(path).write_text(t, encoding="utf-8", newline="")
        print("  已寫入 %s" % path)
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("role")
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    p = ROOT / "characters" / a.role / "卿卿我我.html"
    if not p.exists():
        print("找不到 %s，先跑 tools/海報轉卿卿我我.py" % p, file=sys.stderr)
        return 1
    return run(str(p), a.dry)


if __name__ == "__main__":
    raise SystemExit(main())
