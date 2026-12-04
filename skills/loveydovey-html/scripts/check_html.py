#!/usr/bin/env python3
"""檢查要貼進卿卿我我 App 的 HTML 檔：算字數，找出 App 會擋掉或還沒測過的寫法。

用法：python check_html.py 檔案.html [更多檔案…]
      檔名可以用 * 萬用字元，例如 python check_html.py *.html

輸出三種項目：
  [錯誤] 貼進 App 一定會出問題，要改
  [警告] 沒測過或可能出問題，確認過再決定
  [參考] 不是問題，方便找出最佔字數的地方
只要有任何錯誤，結束代碼就是 1；沒有錯誤是 0。只用 Python 標準函式庫。
"""
import base64
import bisect
import glob
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote

LIMIT = 50_000
NEAR_LIMIT = 45_000
BIG_DATA = 2_000

ERR, WARN, INFO = 0, 1, 2
LABEL = {ERR: '[錯誤]', WARN: '[警告]', INFO: '[參考]'}

SMIL = '改用頁面 <style> 的 @keyframes 加 class'
OFFICIAL = '官方清單列為會移除'
BLOCKED_TAGS = {
    'script': '<script> 會被拿掉，App 不執行 JavaScript',
    'button': f'<button> {OFFICIAL}，改用 <details> 或 tabindex＋:focus',
    'form': f'<form> {OFFICIAL}',
    'textarea': f'<textarea> {OFFICIAL}',
    'select': f'<select> {OFFICIAL}，選單改用 <details>',
    'base': f'<base> {OFFICIAL}',
    'iframe': '<iframe> 在 App 裡是空白的，官方也列為會移除',
    'frame': f'<frame> {OFFICIAL}',
    'object': f'<object> {OFFICIAL}',
    'embed': f'<embed> {OFFICIAL}',
    'slot': f'<slot> {OFFICIAL}',
    'use': 'SVG 的 <use> 會被擋，把圖形直接畫出來',
    'animate': 'SVG 內建動畫 <animate> 不會動，' + SMIL,
    'animatetransform': 'SVG 內建動畫 <animateTransform> 不會動，' + SMIL,
    'video': '<video> 實測在 App 裡不能用（有播放鈕、自動播放都一樣），動態效果改用 @keyframes 或動態 WebP',
    'audio': '<audio> 實測在 App 裡不能用',
}
# 要提醒的標籤：目前能用，但官方說會移除，或還沒在 App 裡測過
UNTESTED_TAGS = {
    'link': '<link> 實測有效，但官方清單列為會移除，之後可能失效；'
            'Google Fonts 建議改用 <style> 裡的 @import url(\'https://fonts.googleapis.com/…\')',
}
# <meta> 會被移除但不影響顯示，放在 <head> 只為了本機預覽，所以不列出
URL_ATTRS = {'src', 'href', 'xlink:href', 'poster', 'srcset', 'data', 'action', 'formaction'}

RE_CSS_URL = re.compile(r'url\(\s*(?:"([^"]*)"|\'([^\']*)\'|([^)\s]*))\s*\)', re.I)
RE_IMPORT = re.compile(r'@import\s+(url\(\s*)?["\']?([^"\')\s;]+)', re.I)
RE_FONT_FACE = re.compile(r'@font-face\s*\{([^}]*)\}', re.I)
RE_DATA = re.compile(r'"(data:[^"]*)"|\'(data:[^\']*)\'|url\(\s*(data:[^)"\']*)\)', re.I)


def short(s, n=40):
    s = ' '.join(s.split())
    return s if len(s) <= n else s[:n] + '…'


class Checker(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.issues = set()
        self.in_head = False
        self.in_style = False
        self.style_chars = 0
        self.attr_style_chars = 0

    def add(self, level, line, msg):
        self.issues.add((level, line, msg))

    # ---------- 標籤與屬性 ----------
    def handle_starttag(self, tag, attrs):
        line = self.getpos()[0]
        if tag == 'head':
            self.in_head = True
        elif tag == 'body':
            self.in_head = False
        if tag in BLOCKED_TAGS:
            self.add(ERR, line, BLOCKED_TAGS[tag])
        if tag in UNTESTED_TAGS:
            self.add(WARN, line, UNTESTED_TAGS[tag])
        if tag == 'style':
            self.in_style = True

        for name, value in attrs:
            value = value or ''
            if name.startswith('on'):
                self.add(ERR, line, f'事件屬性 {name}= 會被拿掉，App 不執行 JavaScript')
            elif name in ('popover', 'popovertarget', 'popovertargetaction'):
                self.add(ERR, line, f'{name} 在 App 裡點了沒反應，改用 <details>')
            elif name == 'style':
                self.attr_style_chars += len(value)
                self.check_css(value, line, block=False)
            elif name in URL_ATTRS:
                if tag in ('use', 'base', 'form', 'iframe', 'frame', 'object', 'embed'):
                    continue  # 標籤本身已經列為錯誤
                urls = [u.split()[0] for u in value.split(',') if u.strip()] if name == 'srcset' else [value]
                for u in urls:
                    self.check_url(u, line, f'<{tag} {name}>', is_link=(tag == 'a' and name == 'href'))

    def handle_endtag(self, tag):
        if tag == 'style':
            self.in_style = False
        elif tag == 'head':
            self.in_head = False

    def handle_data(self, data):
        if self.in_style:
            self.style_chars += len(data)
            self.check_css(data, self.getpos()[0], block=True)

    # ---------- 網址 ----------
    def check_url(self, url, line, where, is_link=False):
        u = url.strip()
        low = u.lower()
        if not u or low.startswith(('https://', 'data:')):
            return
        if low.startswith('javascript:'):
            self.add(ERR, line, f'{where} 用了 javascript: 網址，App 不執行 JavaScript')
        elif low.startswith('http://'):
            self.add(WARN, line, f'{where} 用 http://，可能被擋，改成 https://：{short(u)}')
        elif low.startswith('//'):
            self.add(WARN, line, f'{where} 省略了 https:，寫成完整的 https:// 網址：{short(u)}')
        elif low.startswith('#'):
            if is_link:
                self.add(ERR, line, f'頁內錨點連結 href="{short(u)}" 在 App 裡沒反應，長內容改用 <details> 收合')
            # 其他 #id 參照（SVG 的 url(#漸層)、濾鏡、clipPath、mask）實測可用，不列出
        elif is_link and low.startswith(('mailto:', 'tel:')):
            return
        else:
            self.add(ERR, line, f'{where} 是相對路徑，App 裡找不到這個檔案，改用完整的 https:// 網址：{short(u)}')

    def check_import(self, url, line):
        low = url.strip().lower()
        if low.startswith('https://fonts.googleapis.com/'):
            return
        if low.startswith('https://'):
            self.add(ERR, line, f'@import 載入 Google Fonts 以外的樣式表，{OFFICIAL}（外部 CSS @import）：{short(url)}')
        else:
            self.check_url(url, line, '@import')

    # ---------- CSS ----------
    def check_css(self, css, line0, block):
        def at(pos):
            return line0 + css.count('\n', 0, pos) if block else line0

        if block:
            # < 後面接英文字母、數字、底線、/ 或 !：整個 <style> 會被拿掉（字母、數字實測過）
            hits = [m.start() for m in re.finditer(r'<[A-Za-z0-9_/!]', css)]
            for pos in hits[:5]:
                self.add(ERR, at(pos), f'<style> 內容有「{short(css[pos:pos + 20], 20)}」：'
                                       '< 後面接英文字母、數字、_、/ 或 !，看起來像標籤，App 會把整個 <style> 拿掉，頁面變成沒有樣式')
            if len(hits) > 5:
                self.add(ERR, at(hits[5]), f'<style> 內容還有 {len(hits) - 5} 處這種 <，沒有一一列出')
            # 其他的 <：接空格實測不會被拿掉，接其他符號或中文還沒測過
            others = [m.start() for m in re.finditer(r'<(?![A-Za-z0-9_/!])', css)]
            for pos in others[:3]:
                self.add(WARN, at(pos), f'<style> 內容有「{short(css[pos:pos + 20], 20)}」：'
                                        '< 後面接空格實測不會被拿掉，接其他字元還沒測過；範圍查詢建議改用 max-width／min-width')

        for m in re.finditer(r'@property\b', css, re.I):
            self.add(ERR, at(m.start()), '@property 要有作用就得在 syntax 寫 <angle> 這類字，'
                                         '會讓整段樣式被拿掉；旋轉漸層改用 ::before 轉一塊大漸層')
        for m in re.finditer(r':target\b', css, re.I):
            self.add(ERR, at(m.start()), ':target 要靠 #錨點連結觸發，App 裡錨點沒反應，改用 <details> 或 :focus')
        for m in re.finditer(r'position\s*:\s*fixed', css, re.I):
            self.add(ERR, at(m.start()), 'position:fixed 在 App 裡不會固定在螢幕上，會跟著內容捲動，'
                                         '位置也會跑到 HTML 區塊外框的角落；框內捲動時要黏住可以用 position:sticky')

        imports = set()
        for m in RE_IMPORT.finditer(css):
            u = m.group(2)
            imports.add(u)
            self.check_import(u, at(m.start()))

        font_urls = set()
        for m in RE_FONT_FACE.finditer(css):
            for um in RE_CSS_URL.finditer(m.group(1)):
                u = next(g for g in um.groups() if g is not None)
                font_urls.add(u)
                if not u.lower().startswith('data:'):
                    self.add(WARN, at(m.start()), '@font-face 指向外部字型檔：實測其他網站的字型載不進來，'
                                                  f'改用 Google Fonts 的 <link>／@import，或 data: 內嵌：{short(u)}')

        for m in RE_CSS_URL.finditer(css):
            u = next(g for g in m.groups() if g is not None)
            if u in imports or u in font_urls:
                continue
            self.check_url(u, at(m.start()), 'CSS 的 url()')


def svg_source(head, payload):
    if ';base64' in head.lower():
        try:
            return base64.b64decode(payload + '=' * (-len(payload) % 4)).decode('utf-8', 'replace')
        except ValueError:
            return ''
    return unquote(payload)


def count_chars(text):
    n = len(text)
    n16 = len(text.encode('utf-16-le')) // 2
    return max(n, n16), n16 != n


def check_file(path):
    print(f'== {path} ==')
    try:
        # 文字模式讀檔會把 \r\n 換成 \n，跟貼進輸入框時的算法一致
        text = Path(path).read_text(encoding='utf-8-sig')
    except (OSError, UnicodeDecodeError) as e:
        print(f'  [錯誤] 讀不到檔案：{e}')
        return 1, 0

    c = Checker()
    c.feed(text)
    c.close()

    total, astral = count_chars(text)
    data_uris = []
    for m in RE_DATA.finditer(text):
        g = next(i for i in (1, 2, 3) if m.group(i) is not None)
        data_uris.append((m.start(g), m.group(g)))
    data_chars = sum(len(d) for _, d in data_uris)
    print(f'  字數 {total:,}／{LIMIT:,}'
          f'（<style> {c.style_chars:,}、style 屬性 {c.attr_style_chars:,}、data: 內嵌 {data_chars:,}）')
    if astral:
        print('  （檔案裡有 emoji 這類特殊字元，它們在部分系統算 2 個字元，上面用的是比較大的算法）')

    if total > LIMIT:
        c.add(ERR, 0, f'超過 {LIMIT:,} 字元上限 {total - LIMIT:,} 字元')
    elif total > NEAR_LIMIT:
        c.add(WARN, 0, f'已經超過 {NEAR_LIMIT:,} 字元，剩 {LIMIT - total:,} 字元可以加內容')

    starts = [0] + [m.end() for m in re.finditer('\n', text)]
    for pos, d in data_uris:
        line = bisect.bisect_right(starts, pos)
        head, _, payload = d.partition(',')
        kind = head[5:].split(';')[0]
        if 'svg' in kind:
            src = svg_source(head, payload)
            if re.search(r'<(animate|animatetransform)\b', src, re.I):
                c.add(ERR, line, 'data: 圖片裡的 SVG 內建動畫不會動，' + SMIL)
            elif re.search(r'<(set|animatemotion)\b', src, re.I):
                c.add(WARN, line, 'data: 圖片裡的 <set>／<animateMotion> 還沒測過（直接寫在頁面上的實測會動）')
        if len(d) >= BIG_DATA:
            c.add(INFO, line, f'data: 內嵌的 {kind} 佔 {len(d):,} 字元')

    errors = sum(1 for i in c.issues if i[0] == ERR)
    warns = sum(1 for i in c.issues if i[0] == WARN)
    for level, line, msg in sorted(c.issues):
        where = f'第 {line} 行：' if line else '整份：'
        print(f'  {LABEL[level]} {where}{msg}')
    print(f'  結果：{errors} 個錯誤、{warns} 個警告')
    return errors, warns


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    paths = []
    for a in argv:
        paths.extend(sorted(glob.glob(a)) if any(ch in a for ch in '*?[') else [a])
    if not paths:
        print('找不到符合的檔案')
        return 2
    total_errors = 0
    for i, p in enumerate(paths):
        if i:
            print()
        errors, _ = check_file(p)
        total_errors += errors
    return 1 if total_errors else 0


if __name__ == '__main__':
    try:
        sys.stdout.reconfigure(errors='replace')
    except AttributeError:
        pass
    sys.exit(main(sys.argv[1:]))
