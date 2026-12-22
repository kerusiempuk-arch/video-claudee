"""Pewangi poket: anjak gambar (bukan audio) ikut VIDEO_AT dalam pewangi_poket.py + bayang belakang teks. Jalankan selepas build.py.
Usage: python3 -I styles/style-4/projects/pewangi_poket_video.py <work_dir>"""
import os, re, runpy, sys
C = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "pewangi_poket.py"))
f = os.path.join(sys.argv[1], "index.html")
s = open(f).read()
for a, v in C["VIDEO_AT"].items():
    s, n = re.subn(rf'(<video[^>]*\bid="seg\d+"[^>]*data-media-start="){re.escape(str(a))}"', rf'\g<1>{v}"', s)
    if n != 1:
        sys.exit(f"segmen {a} tak jumpa ({n})")
# bayang gelap lembut di belakang tajuk & kapsyen (latar ada bekas hijau/putih, meja cerah)
shade = ('<div id="shade" style="position:absolute;inset:0;background:'
         'linear-gradient(to bottom,rgba(5,9,15,.78) 0,rgba(5,9,15,.62) 260px,rgba(5,9,15,0) 480px),'
         'linear-gradient(to bottom,rgba(5,9,15,0) 1260px,rgba(5,9,15,.5) 1370px,rgba(5,9,15,.5) 1460px,rgba(5,9,15,0) 1600px)"></div>')
s, n = re.subn(r'(<div[^>]*\bid="bg"[^>]*>.*?)(\n\s*</div>)', lambda m: m[1] + "\n        " + shade + m[2], s, count=1, flags=re.S)
if n != 1:
    sys.exit("#bg tak jumpa")
key = 'window.__timelines["main"] = tl;'
if s.count(key) != 1:
    sys.exit("timeline tak jumpa")
s = s.replace(key, f'tl.to("#shade", {{ opacity: 0, duration: 0.3 }}, {C["CTA"]["at"]});\n      ' + key)
open(f, "w").write(s)
print("gambar dianjak:", len(C["VIDEO_AT"]), "segmen")
