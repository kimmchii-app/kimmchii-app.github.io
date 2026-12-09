# -*- coding: utf-8 -*-
"""檢查要貼進鴨答（Caveduck）介紹欄的 HTML 片段。

用法：python check_html.py 檔案.html [更多檔案…]
檔名可以用 *。只用標準函式庫。

有錯誤時結束代碼 1，沒有錯誤是 0。
規則出處在 ../references/support.md，標成「未測」的寫法這裡只給警告。
"""

import glob
import io
import os
import re
import sys

LIMIT = 15000
WARN_AT = 13500

# 實測會被鴨答拿掉的標籤。被拿掉時裡面的文字還會留下來黏成一行，所以算錯誤。
BROKEN_TAGS = [
    (u"<ul>／<ol>／<li>", r"<(?:ul|ol|li)\b",
     u"項目符號和換行都沒了，文字會黏成一行。改用 Markdown 的「- 項目」，前後空一行"),
    (u"<table>", r"<(?:table|tr|td|th|thead|tbody)\b",
     u"儲存格文字會黏成一行。改用 Markdown 表格，前後空一行"),
    (u"<details>／<summary>", r"<(?:details|summary)\b",
     u"收不起來，summary 和內容會全部攤開。改成拆區塊"),
    (u"inline SVG", r"<svg\b",
     u"圖形整個不見。改用 emoji、圖片網址，或用 div 拼出圖形"),
    (u"<blockquote>", r"<blockquote\b",
     u"左邊的線和縮排都沒了。Markdown 的「> 引用」也不行，只能用 div 加 border-left 自己刻"),
    (u"<code>", r"<code\b",
     u"深色底不見。改用 Markdown 的單個反引號"),
    (u"<pre>", r"<pre\b",
     u"換行和縮排都沒了，整段會變一行。改用 Markdown 的三個反引號區塊，縮排會保留"),
    (u"<iframe>", r"<iframe\b",
     u"完全沒有框。改放縮圖再用 a 連出去"),
    (u"<video> / <audio>", r"<(?:video|audio)\b",
     u"連播放器外框都沒有。改放縮圖再用 a 連出去"),
    (u"<input> / <button>", r"<(?:input|button)\b",
     u"兩個都看不到。介紹欄沒有互動，內容要一次攤開"),
    (u"<picture> / <source>", r"<(?:picture|source)\b",
     u"source 被拿掉，只剩裡面 img 的 src 生效。直接寫 img 就好"),
]

# 還沒在鴨答實測過的標籤：用了會給警告
UNTESTED_TAGS = [
    (u"<b> / <i> / <u> / <small>", r"<(?:b|i|u|small)\b"),
    (u"<img srcset>", r"<img[^>]*\bsrcset\s*="),
]

# 還沒在鴨答實測過的 CSS 屬性
UNTESTED_CSS = [
    (u"position:fixed", r"position\s*:\s*fixed"),
    (u"word-break", r"word-break\s*:"),
]


def find_relative_resources(text):
    """抓出 src / href / url() 裡不是完整網址、也不是 data: 的資源。"""
    bad = []
    for m in re.finditer(r"""(?:src|href)\s*=\s*["']([^"']+)["']""", text, re.I):
        v = m.group(1).strip()
        if not v or v.startswith(("https://", "http://", "data:", "mailto:", "#")):
            continue
        bad.append(v)
    for m in re.finditer(r"""url\(\s*["']?([^"')]+)["']?\s*\)""", text, re.I):
        v = m.group(1).strip()
        if v.startswith(("https://", "http://", "data:")):
            continue
        bad.append(v)
    return bad


def check(path):
    with io.open(path, encoding="utf-8") as f:
        text = f.read()

    n = len(text)
    style_attrs = sum(len(m.group(0)) for m in re.finditer(
        r"""style\s*=\s*["'][^"']*["']""", text, re.I))
    data_uris = [m.group(0) for m in re.finditer(r"data:[^\"')\s]+", text)]
    data_chars = sum(len(d) for d in data_uris)

    errors = []
    warnings = []
    notes = []

    # 錯誤
    if n > LIMIT:
        errors.append(u"超過 %d 字元上限（目前 %s），多出來的會被鴨答截掉" % (LIMIT, format(n, ",")))
    if re.search(r"<style\b", text, re.I):
        errors.append(u"有 <style> 區塊：鴨答會整段拿掉，所有 class 跟著失效，版面會變成純文字。樣式改寫到標籤的 style 屬性上")
    if re.search(r"<script\b", text, re.I):
        errors.append(u"有 <script>：不要用")
    for m in re.finditer(r"\son[a-z]+\s*=", text, re.I):
        errors.append(u"有事件屬性 %s：不要用" % m.group(0).strip())
        break
    if re.search(r"""["'(]\s*javascript:""", text, re.I):
        errors.append(u"有 javascript: 網址：不要用")
    if re.search(r"""\sclass\s*=\s*["']""", text, re.I):
        errors.append(u"有 class 屬性：沒有 <style> 就沒有作用，樣式要寫在 style 屬性上")
    rel = find_relative_resources(text)
    if rel:
        errors.append(u"有相對路徑的資源（%s）：鴨答沒有地方放檔案，要用完整的 https 網址"
                      % u"、".join(sorted(set(rel))[:3]))
    for name, pat, how in BROKEN_TAGS:
        if re.search(pat, text, re.I):
            errors.append(u"有 %s：鴨答會拿掉這個標籤，%s" % (name, how))

    # 警告
    if n > WARN_AT and n <= LIMIT:
        warnings.append(u"字數 %s，離 %d 上限不遠了，再加內容前先精簡" % (format(n, ","), LIMIT))
    for tag in ("!doctype", "html", "head", "body"):
        if re.search(r"<%s\b" % re.escape(tag), text, re.I):
            warnings.append(u"有 <%s>：介紹欄只要內容片段，從外層 <div> 開始貼就好" % tag)
    if re.search(r"""(?:src|href)\s*=\s*["']http://""", text, re.I):
        warnings.append(u"有 http:// 的資源：改用 https")
    if re.search(r"""\sid\s*=\s*["']""", text, re.I):
        warnings.append(u"有 id 屬性：沒有 <style> 和錨點的話用不到，可以刪掉省字數")
    for name, pat in UNTESTED_TAGS + UNTESTED_CSS:
        if re.search(pat, text, re.I):
            warnings.append(u"用到 %s：support.md 裡還是「未測」，請先做測試卡確認" % name)

    # 參考
    for d in data_uris:
        if len(d) >= 2000:
            notes.append(u"data: 內嵌 %s 字元（%s…）" % (format(len(d), ","), d[:40]))

    print(u"== %s ==" % path)
    print(u"  字數 %s／%s（style 屬性 %s、data: 內嵌 %s）"
          % (format(n, ","), format(LIMIT, ","), format(style_attrs, ","), format(data_chars, ",")))
    for e in errors:
        print(u"  [錯誤] %s" % e)
    for w in warnings:
        print(u"  [警告] %s" % w)
    for t in notes:
        print(u"  [參考] %s" % t)
    print(u"  結果：%d 個錯誤、%d 個警告" % (len(errors), len(warnings)))
    return len(errors)


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    paths = []
    for a in argv[1:]:
        hit = glob.glob(a)
        paths.extend(hit if hit else [a])
    if not paths:
        print(u"找不到檔案")
        return 2
    total = 0
    for p in paths:
        if not os.path.isfile(p):
            print(u"== %s ==\n  [錯誤] 找不到檔案" % p)
            total += 1
            continue
        total += check(p)
    return 1 if total else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv))
