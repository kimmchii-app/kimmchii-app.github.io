#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把轉換出來的卿卿我我 HTML 壓到 50,000 字元以內。

給那些海報本身就太長、光靠轉換塞不進 App 的角色用。
做法由輕到重，每一步都報字數，夠了就停：

  1. SVG 壓縮        座標四捨五入到小數一位，標籤之間的空白拿掉
  2. 去掉縮排        HTML 每行開頭的空白
  3. 共用屬性提到父層  同一張 SVG 裡重複的 fill/stroke 等等，靠繼承少寫幾十次
  4. 清掉用不到的 CSS  選擇器指向的 class 已經不在畫面上
  5. 拿掉裝飾用 SVG    只動 aria-hidden="true" 的，那是作者自己標成純裝飾的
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


def step_svg(t):
    def one(mm):
        s = re.sub(r">\s+<", "><", mm.group(0))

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
    return re.sub(r"<svg\b.*?</svg>", one, t, flags=re.S)


def step_indent(t):
    t = re.sub(r"\n[ \t]+", "\n", t)
    return re.sub(r"\n{2,}", "\n", t)


def step_hoist(t):
    """同一張 SVG 裡重複出現的呈現屬性，提到 <svg> 上靠繼承；
       值不一樣的子元素留著自己的，會蓋過父層。"""
    def one(mm):
        s = mm.group(0)
        head = re.match(r"<svg\b[^>]*>", s).group(0)
        body = s[len(head):-len("</svg>")]
        add = []
        for attr in INHERIT:
            vals = re.findall(r'\s%s="([^"]*)"' % attr, body)
            if len(vals) < 2 or re.search(r'\s%s="' % attr, head):
                continue
            top, n = collections.Counter(vals).most_common(1)[0]
            if n < 2:
                continue
            body = re.sub(r'\s%s="%s"' % (attr, re.escape(top)), "", body)
            add.append('%s="%s"' % (attr, top))
        return (head[:-1] + " " + " ".join(add) + ">" + body + "</svg>") if add else s
    return re.sub(r"<svg\b.*?</svg>", one, t, flags=re.S)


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


def step_drop_decor(t):
    n = len(re.findall(r'<svg\b[^>]*aria-hidden="true"', t))
    return re.sub(r'<svg\b[^>]*aria-hidden="true".*?</svg>\s*', "", t, flags=re.S), n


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
