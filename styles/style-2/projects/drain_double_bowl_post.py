"""Pelarasan untuk video drain_double_bowl SAHAJA (build.py tak diubah) – jalankan selepas build.py.
Orang duduk di kiri frame → rel + label pindah ke kanan (tak kena muka); kapsyen semasa CTA naik ke 655
(CAPTION_Y video ni 760, bertindih senarai CTA).
Guna: python3 -I styles/style-2/projects/drain_double_bowl_post.py work/new/hf"""
import re, sys, os
comp = os.path.join(sys.argv[1], "compositions")
CTA_START = 28.57

def patch(name, fn):
    p = os.path.join(comp, name); s = open(p).read(); n = fn(s)
    assert n != s, f"{name}: tiada perubahan"
    open(p, "w").write(n)

def rail(s):
    for a, b in [("#rl { position: absolute; left: 0;", "#rl { position: absolute; right: 0;"),
                 ("#rl-track { position: absolute; left: 58px;", "#rl-track { position: absolute; right: 58px;"),
                 ("#rl-fill { position: absolute; left: 58px;", "#rl-fill { position: absolute; right: 58px;"),
                 ("#rl-node { position: absolute; left: 41px;", "#rl-node { position: absolute; right: 41px;"),
                 ("#rl-label { position: absolute; left: 124px;", "#rl-label { position: absolute; right: 124px;"),
                 (".rp { position: absolute; left: 0;", ".rp { position: absolute; right: 0;")]:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    return s.replace("x: -40", "x: 40").replace("x: -12", "x: 12")

def caps(s):
    return re.sub(r'(<div id="cp\d+" class="clip cap") (data-start="([\d.]+)")',
                  lambda m: f'{m[1]} style="top: 655px" {m[2]}' if float(m[3]) >= CTA_START - 0.1 else m[0], s)

patch("rail.html", rail)
patch("captions.html", caps)
