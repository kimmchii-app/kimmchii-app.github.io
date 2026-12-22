# -*- coding: utf-8 -*-
"""檢查要貼進 MYMI 詳細說明欄位的 HTML 片段。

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

LIMIT = 100000
WARN_AT = 90000
CREATOR_LIMIT = 10000   # 創作者頁（自我介紹）的上限，詳細說明欄位是 LIMIT

# 實測會被 MYMI 拿掉的標籤。被拿掉時裡面的文字還會留下來黏成一段，所以算錯誤。
BROKEN_TAGS = [
    (u"<details>／<summary>", r"<(?:details|summary)\b",
     u"收不起來，summary 和內容會全部攤開。改成拆區塊，用標題和留白分開"),
    (u"<input> / <button>", r"<(?:input|button)\b",
     u"兩個都看不到。詳細說明沒有互動，內容要一次攤開"),
    (u"<form> / <textarea> / <select>", r"<(?:form|textarea|select)\b",
     u"全部被拿掉"),
    (u"<progress> / <meter>", r"<(?:progress|meter)\b",
     u"進度條不會出現。改用兩個 div 疊出來的長條"),
    (u"inline SVG", r"<svg\b",
     u"圖形整個不見。改成 data: SVG 寫進 CSS 背景圖，或用 emoji、圖片網址"),
    (u"<picture> / <source>", r"<(?:picture|source)\b",
     u"source 被拿掉，只剩裡面 img 的 src 生效。直接寫 img 就好"),
    (u"<video> / <audio>", r"<(?:video|audio)\b",
     u"連播放器外框都沒有。改放縮圖再用 a 連出去"),
    (u"<iframe>", r"<iframe\b",
     u"完全沒有框"),
    (u"<link>", r"<link\b",
     u"被拿掉，Google Fonts 載不進來。字型只能用裝置內建的"),
]

# 還沒在 MYMI 實測過的寫法：用了會給警告
UNTESTED = [
    (u"<img srcset>", r"<img[^>]*\bsrcset\s*="),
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


def find_wide(text):
    """抓出寫死的大寬度。詳細說明不是隔離區，超寬會讓整個介紹頁左右拉。"""
    wide = []
    for m in re.finditer(r"(?:^|[;\"'\s])(?:min-)?width\s*:\s*(\d+)px", text, re.I):
        if int(m.group(1)) > 600:
            wide.append(m.group(0).strip(" ;\"'"))
    return wide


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
        errors.append(u"超過 %s 字元上限（目前 %s）" % (format(LIMIT, ","), format(n, ",")))
    if re.search(r"<style\b", text, re.I):
        errors.append(u"有 <style> 區塊：MYMI 會整段拿掉，所有 class 跟著失效，版面會變成純文字。"
                      u"樣式改寫到標籤的 style 屬性上")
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
        errors.append(u"有相對路徑的資源（%s）：MYMI 沒有地方放檔案，要用完整的 https 網址"
                      % u"、".join(sorted(set(rel))[:3]))
    for name, pat, how in BROKEN_TAGS:
        if re.search(pat, text, re.I):
            errors.append(u"有 %s：MYMI 會拿掉這個標籤，%s" % (name, how))
    if re.search(r"""<img[^>]*\bsrc\s*=\s*["']\s*data:""", text, re.I):
        errors.append(u"有 <img> 用 data: 圖片：出不來。data: 只有寫在 CSS 背景圖裡可以用")
    if re.search(r"""<img[^>]*\s(?:width|height)\s*=""", text, re.I):
        errors.append(u"有 <img> 的 width／height 屬性：會被拿掉，照片變原比例。尺寸寫在 style 裡")
    if re.search(r"""href\s*=\s*["']#""", text, re.I):
        errors.append(u"有 # 開頭的頁內錨點：點了沒反應")
    for m in re.finditer(r"\{\{\s*[A-Za-z_]+\s*\}\}", text):
        errors.append(u"有 %s 這種巨集：詳細說明不會替換，會原樣顯示大括號。圖片請用完整的 https 網址"
                      % m.group(0))
        break

    # 警告
    if WARN_AT < n <= LIMIT:
        warnings.append(u"字數 %s，離 %s 上限不遠了，再加內容前先精簡"
                        % (format(n, ","), format(LIMIT, ",")))
    if CREATOR_LIMIT < n <= LIMIT:
        warnings.append(u"字數 %s：貼在創作者頁（自我介紹）會超過 %s 字元上限；詳細說明欄位不受影響"
                        % (format(n, ","), format(CREATOR_LIMIT, ",")))
    for tag in ("!doctype", "html", "head", "body"):
        if re.search(r"<%s\b" % re.escape(tag), text, re.I):
            warnings.append(u"有 <%s>：貼得進去但不會解鎖任何東西，從外層 <div> 開始貼就好" % tag)
    if re.search(r"""(?:src|href)\s*=\s*["']http://""", text, re.I):
        warnings.append(u"有 http:// 的資源：改用 https")
    if re.search(r"""\sid\s*=\s*["']""", text, re.I):
        warnings.append(u"有 id 屬性：沒有 <style> 和錨點的話用不到，可以刪掉省字數")
    if re.search(r"""target\s*=\s*["']_blank""", text, re.I):
        warnings.append(u"有 target=\"_blank\"：沒生效，連結還是在同一個分頁開，可以刪掉")
    if re.search(r"\b100vw\b", text, re.I):
        warnings.append(u"有 100vw：會讓整個介紹頁左右拉。改用百分比寬度")
    wide = find_wide(text)
    if wide:
        warnings.append(u"有寫死的大寬度（%s）：外面要包一層 overflow-x:auto，不然整個介紹頁會左右拉"
                        % u"、".join(sorted(set(wide))[:3]))
    if re.search(r"(?<![-\w])min-width\s*:", text, re.I):
        warnings.append(u"有 min-width：在創作者頁沒有作用。改用 width:max(39%,172px) 這種寫法，或用內距撐寬")
    for m in re.finditer(r"<img\b[^>]*>", text, re.I):
        tag = m.group(0)
        if re.search(r"(?<![-\w])height\s*:\s*100%", tag, re.I) and not re.search(r"position\s*:\s*absolute", tag, re.I):
            warnings.append(u"有 <img> 用 height:100%：在創作者頁會失效，圖片照原比例撐高外框。"
                            u"改成外框 overflow:hidden、圖片絕對定位")
            break
    for name, pat in UNTESTED:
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
