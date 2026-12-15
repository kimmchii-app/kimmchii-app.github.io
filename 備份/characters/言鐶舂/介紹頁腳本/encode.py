# 把 export.mjs 輸出的 PNG 壓成 intro-*.webp。用法：python encode.py PNG資料夾 輸出資料夾
import glob, os, sys
from PIL import Image
d, o = sys.argv[1:3]
for n in ("squid", "dock", "bed", "fight", "stall", "relation", "end"):
    m = Image.open(f"{d}/{n}.png").convert("RGBA")
    if m.getchannel("A").getextrema()[0] == 255:
        m = m.convert("RGB")
    m.save(f"{o}/intro-{n}.webp", quality=84, method=6, alpha_quality=90)
# 墨漬：第一格就是暈開後的樣子，平台不播動畫時也看得到墨
fr = sorted(glob.glob(d + "/ink_*.png"))
ims = [Image.open(f).convert("RGB") for f in fr]
du = [int(f[:-4].split("_")[-1]) for f in fr]
ims = [m.resize((720, round(m.height * 720 / m.width)), Image.LANCZOS) for m in ims]
blank, last = ims[0], ims[-1]
seq = [last] + [Image.blend(last, blank, k) for k in (.25, .5, .75)] + ims
dur = [3500, 90, 90, 90, 500] + du[1:-1] + [3500]
f = o + "/intro-ink.webp"
seq[0].save(f, save_all=True, append_images=seq[1:], duration=dur, loop=0, quality=72, method=6, minimize_size=True)
m = Image.open(f)
print("ink", m.size, m.n_frames, "frames", os.path.getsize(f) // 1024, "KB", sum(dur) / 1000, "s", len(seq) == len(dur))
