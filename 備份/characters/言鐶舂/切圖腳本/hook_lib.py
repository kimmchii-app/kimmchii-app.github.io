import sys
from PIL import Image, ImageChops, ImageFilter

X0, X1, Y0 = 150, 1110, 36       # 圖框左右、上緣（原圖座標）
CUT = 414                         # 水面下緣
ROPE_TOP = 400                    # 繩子露出來的位置
AXIS = 510                        # 繩子的中心線

def load(src):
    im = Image.open(src).convert("RGB")
    W, H = im.size
    r, g, b = im.split()
    mx = ImageChops.lighter(ImageChops.lighter(r, g), b)
    LO, HI = 10, 232
    alpha = mx.point(lambda v: 0 if v <= LO else 255 if v >= HI else round((v - LO) * 255 / (HI - LO)))
    def unpre(ch):
        c, a = ch.load(), alpha.load()
        o = Image.new("L", (W, H)); op = o.load()
        for y in range(H):
            for x in range(W):
                av = a[x, y]
                op[x, y] = 255 if av == 0 else min(255, round(c[x, y] * 255 / av))
        return o
    rgba = Image.merge("RGBA", (unpre(r), unpre(g), unpre(b), alpha))
    red = Image.new("L", (W, H)); rp = red.load()
    R, G, B = r.load(), g.load(), b.load()
    for y in range(H):
        for x in range(W):
            if R[x, y] - max(G[x, y], B[x, y]) > 35:
                rp[x, y] = 255
    return im, rgba, mx, red

def top_layer(rgba, red):
    """小樓和水面：左右淡出，水面裡那一小段粗繩子拿掉"""
    box = (X0, 40, X1, CUT)
    top = rgba.crop(box)
    tw, th = top.size
    ramp = Image.new("L", (tw, 1)); rp = ramp.load()
    F = round(tw * 0.14)
    for x in range(tw):
        t = min(1.0, min(x, tw - 1 - x) / F)
        rp[x, 0] = round(255 * (t * t * (3 - 2 * t)))
    a = ImageChops.multiply(top.getchannel("A"), ramp.resize((tw, th)))
    hole = red.crop(box).filter(ImageFilter.MaxFilter(5))
    a = ImageChops.multiply(a, ImageChops.invert(hole))
    top.putalpha(a)
    return top, box

def rope_period(mx):
    """繩子紋路的週期：比對往下位移後的相似度"""
    x0, x1, y0, y1 = 500, 520, 420, 596
    px = mx.load()
    best = []
    for p in range(6, 70):
        d = n = 0
        for y in range(y0, y1 - p):
            for x in range(x0, x1):
                d += abs(px[x, y] - px[x, y + p]); n += 1
        best.append((d / n, p))
    best.sort()
    return best[:6]

def hook_layer(rgba, s, rope_len, period=None, seam_y=470):
    """繩子＋繩結＋鉤子，整層縮成 s 倍。rope_len 是縮小後繩子的長度（原圖座標的單位）"""
    xa, xb = 345, 555
    KNOT = 598                                    # 這一列以下是繩結和鉤子
    rope = rgba.crop((xa, CUT, xb, KNOT))         # 184 列
    tail = rgba.crop((xa, KNOT, xb, 934))
    need = round(rope_len / s)                    # 縮小前要的繩長
    h0 = rope.size[1]
    if need <= h0:
        rope_full = rope.crop((0, h0 - need, xb - xa, h0))
    else:
        extra = need - h0
        k = -(-extra // period)                   # 要補幾個週期
        seg_top = seam_y - CUT
        seg = rope.crop((0, seg_top, xb - xa, seg_top + period))
        rope_full = Image.new("RGBA", (xb - xa, h0 + k * period), (0, 0, 0, 0))
        rope_full.paste(rope.crop((0, 0, xb - xa, seg_top)), (0, 0))
        y = seg_top
        for _ in range(k):
            rope_full.paste(seg, (0, y)); y += period
        rope_full.paste(rope.crop((0, seg_top, xb - xa, h0)), (0, y))
        cut = rope_full.size[1] - need
        rope_full = rope_full.crop((0, cut, xb - xa, rope_full.size[1]))
    full = Image.new("RGBA", (xb - xa, rope_full.size[1] + tail.size[1]), (0, 0, 0, 0))
    full.paste(rope_full, (0, 0)); full.paste(tail, (0, rope_full.size[1]))
    out = full.resize((round(full.size[0] * s), round(full.size[1] * s)), Image.LANCZOS)
    axis = (AXIS - xa) * s                        # 繩子中心線在縮小後圖層裡的 x
    return out, axis
