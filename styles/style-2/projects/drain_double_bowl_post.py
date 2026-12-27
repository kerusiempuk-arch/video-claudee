"""Khas video drain_double_bowl: letak paras kapsyen ikut CAPTION_YS (kamera naik turun).
Guna selepas build.py: python3 -I drain_double_bowl_post.py <hf_dir>"""
import os, re, runpy, sys
C = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "drain_double_bowl.py"))
p = os.path.join(sys.argv[1], "compositions", "captions.html")
s, i, start = open(p).read(), 0, 0.0
divs = list(re.finditer(r'<div[^>]*class="[^"]*\bcap\b[^"]*"', s))
assert len(divs) == len(C["CAPTIONS"]), (len(divs), len(C["CAPTIONS"]))
out, pos = [], 0
for m, (end, words) in zip(divs, C["CAPTIONS"]):
    y = [v for t, v in C["CAPTION_YS"] if t <= words[0][1] + 0.001 or t == 0][-1]
    out += [s[pos:m.end()], f' style="top:{y}px"']
    pos = m.end()
open(p, "w").write("".join(out) + s[pos:])
print("kapsyen:", len(divs))

# Label rail langkah 1-3 ke kanan: kepala berada di kiri frame, label asal (x 124) menutup mata
p = os.path.join(sys.argv[1], "compositions", "rail.html")
s = open(p).read()
for i in range(3):
    s, n = re.subn(rf'id="rl-p{i}"', f'id="rl-p{i}" style="left:476px"', s, count=1)
    assert n == 1
open(p, "w").write(s)
