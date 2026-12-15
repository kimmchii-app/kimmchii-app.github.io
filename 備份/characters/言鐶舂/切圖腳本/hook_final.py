# 把鐵鉤原圖切成 hook-tower.webp 和 hook-hook.webp 兩層，需要 Pillow。
# 用法：python hook_final.py 原圖 Pillow所在資料夾 檢查圖資料夾 輸出資料夾
# Pillow 已經裝好時，第二個參數填 . 就可以。
import sys, os, json
sys.path.append(sys.argv[2]); sys.path.append(sys.argv[3])
from PIL import Image
import hook_lib as L
src, out_dir, tmp = sys.argv[1], sys.argv[4], sys.argv[3]
S, ROPE = 0.5, 180                     # 鉤子縮成一半；繩子露在水面下的長度
im, rgba, mx, red = L.load(src)

# 找接縫：哪一段繩子接回自己最不明顯
px = mx.load()
best = None
for seg in range(56, 131):
    for y0 in range(424, 596 - seg - 12):
        d = n = 0
        for dy in range(-6, 6):
            for x in range(499, 521):
                d += abs(px[x, y0 + dy] - px[x, y0 + seg + dy]); n += 1
        if best is None or d / n < best[0]:
            best = (d / n, y0, seg)
print("best seam (diff, y0, seg):", best)
_, y0, seg = best

xa, xb, KNOT = 345, 555, 598
rope = rgba.crop((xa, L.CUT, xb, KNOT))
tail = rgba.crop((xa, KNOT, xb, 934))
need = round(ROPE / S)
h0 = rope.size[1]
extra = need - h0
k = -(-extra // seg)
st = y0 - L.CUT
piece = rope.crop((0, st, xb - xa, st + seg))
long = Image.new("RGBA", (xb - xa, h0 + k * seg), (0, 0, 0, 0))
long.paste(rope.crop((0, 0, xb - xa, st)), (0, 0))
y = st
for _ in range(k):
    long.paste(piece, (0, y)); y += seg
long.paste(rope.crop((0, st, xb - xa, h0)), (0, y))
long = long.crop((0, long.size[1] - need, xb - xa, long.size[1]))
hook = Image.new("RGBA", (xb - xa, need + tail.size[1]), (0, 0, 0, 0))
hook.paste(long, (0, 0)); hook.paste(tail, (0, need))
# 左邊留白裁掉（鉤尖在最左邊），右邊也收緊
bb = hook.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
print("hook content bbox", bb, "of", hook.size)
hook = hook.crop((bb[0] - 4, 0, bb[2] + 4, bb[3] + 4))
ax_full = (L.AXIS - xa) - (bb[0] - 4)          # 繩子中心線在圖層裡的 x

top, tbox = L.top_layer(rgba, red)
BW = L.X1 - L.X0
hw, hh = hook.size[0] * S, hook.size[1] * S    # 顯示大小（原圖座標的單位）
BH = round((L.ROPE_TOP - L.Y0) + hh + 16)
def pct(v): return round(v * 100, 2)
info = {
  "box": [BW, BH], "ratio_pct": pct(BH / BW),
  "top": {"size": top.size, "top": pct((tbox[1] - L.Y0) / BH)},
  "hook": {"size": hook.size, "left": pct((L.AXIS - L.X0 - ax_full * S) / BW), "top": pct((L.ROPE_TOP - L.Y0) / BH),
           "width": pct(hw / BW), "origin_x": pct(ax_full / hook.size[0])},
  "hook_mid_y": pct((L.ROPE_TOP - L.Y0 + (need + (760 - KNOT)) * S) / BH),
  "tower_mid_y": pct((215 - L.Y0) / BH),
}
print(json.dumps(info, indent=1))
top.save(os.path.join(out_dir, "hook-tower.webp"), quality=86, method=6, alpha_quality=92)
hook.save(os.path.join(out_dir, "hook-hook.webp"), quality=86, method=6, alpha_quality=92)
for n in ("hook-tower.webp", "hook-hook.webp"):
    print(n, os.path.getsize(os.path.join(out_dir, n)))

# 檢查圖：合成結果，和繩子放大三倍
bg = Image.new("RGBA", (BW, BH), (28, 31, 36, 255))
small = hook.resize((round(hw), round(hh)), Image.LANCZOS)
bg.alpha_composite(small, (round(L.AXIS - L.X0 - ax_full * S), L.ROPE_TOP - L.Y0))
bg.alpha_composite(top, (0, tbox[1] - L.Y0))
bg.convert("RGB").save(os.path.join(tmp, "hook_check2.jpg"), quality=90)
zr = Image.new("RGBA", (120, need + 60), (28, 31, 36, 255))
zr.alpha_composite(hook.crop((round(ax_full) - 60, 0, round(ax_full) + 60, need + 60)))
zr = zr.resize((zr.size[0] * 2, zr.size[1] * 2), Image.LANCZOS).rotate(90, expand=True)
zr.convert("RGB").save(os.path.join(tmp, "hook_rope.jpg"), quality=92)
j = bg.crop((250, 300, 470, 440)).resize((880, 560), Image.LANCZOS)
j.convert("RGB").save(os.path.join(tmp, "hook_joint.jpg"), quality=92)
