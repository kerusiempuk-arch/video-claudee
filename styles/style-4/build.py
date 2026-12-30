"""Style 4 (HyperFrames) – "lime explainer": jana projek HyperFrames dari video mentah + config projek.

Rujukan: video Steam Knee Warmer (Drive 1TBZwfiknzWRRfQmFnm40-vJ-w6VbTzDS). Rupa:
  - aksen hijau lime #8FD43A, fon Plus Jakarta Sans (tebal) + JetBrains Mono (label)
  - HOOK: kad kelabu lut sinar kiri atas (kicker kecil, tajuk besar + garis hijau, sub dengan kata hijau)
  - LABELS: pil monospace gelap kiri atas dengan titik hijau ("● BUKA PEK")
  - HEADLINES: satu baris teks besar di atas kepala (putih + hijau), bertukar ikut ayat
  - PANELS: skrin penuh navy – label "● SPESIFIKASI", tajuk 2 baris (putih + hijau), senarai 01/02/03 bergaris hijau,
    kad gambar produk condong + PiP footage (bucu bulat) kanan bawah
  - kapsyen perkataan demi perkataan (putih, kata kunci hijau); turun ke bawah semasa panel; tiada semasa CTA
  - CTA: footage digelapkan, gambar produk condong kanan atas, blok kiri bawah (kicker italik hijau, nama 2 baris,
    deskripsi, butang kuning "Tekan beg kuning")

Guna (dari root repo):
  python3 -I styles/style-4/build.py <raw.mp4> <projects/nama.py> <work_dir> [--plan | --cut-audio out.wav]
Potongan / suara bersih / kecerahan sama dengan Style 1.
"""
import html, json, math, os, runpy, shutil, subprocess, sys, wave, array

HERE = os.path.dirname(os.path.abspath(__file__))
CLI = os.path.expanduser("~/.claude/skills/hyperframes/scripts/plugin-cli.mjs")
RNN_URL = "https://raw.githubusercontent.com/GregorR/rnnoise-models/master/conjoined-burgers-2018-08-28/cb.rnnn"
RNN = os.path.expanduser("~/.cache/style1/cb.rnnn")

RAW, PROJ, W = sys.argv[1], sys.argv[2], sys.argv[3]
C = runpy.run_path(PROJ)

REMOVE = C.get("REMOVE", [])
SILENCE_DB = C.get("SILENCE_DB", -38)
MIN_SIL = C.get("MIN_SILENCE", 0.30)
PAD = C.get("PAD", 0.06)
PUNCH = C.get("PUNCH", 1.08)
TAIL = C.get("TAIL", 0.0)
PUNCH_Y = C.get("PUNCH_Y", 0.3)
CAPTION_Y = C.get("CAPTION_Y", 1380)
CAPTION_Y_PANEL = C.get("CAPTION_Y_PANEL", 1730)
HEAD_Y = C.get("HEAD_Y", 105)
ZOOM = C.get("ZOOM", 0.04)
DENOISE = C.get("DENOISE", True)
DARK_Y = C.get("DARK_Y", 110)
BRIGHTEN = C.get("BRIGHTEN", "auto")
CAPTION_PILL = C.get("CAPTION_PILL", False)   # produk cerah/pucat → kapsyen dalam pil gelap
CTA_DARK = C.get("CTA_DARK", False)           # produk cerah/pucat → bahagian bawah CTA lebih gelap
SHADE = C.get("SHADE", False)                 # latar cerah/hijau → bayang gelap lembut di belakang tajuk & kapsyen (hilang semasa CTA)
VIDEO_AT = C.get("VIDEO_AT", {})              # tiada muka: {mula segmen ASAL: mula gambar} – anjak gambar sahaja, audio kekal

GREEN = "#8FD43A"
NAVY_TOP, NAVY_BOT = "#111826", "#05090F"
YELLOW = "#FDD408"


def sh(cmd, **kw):
    return subprocess.run(cmd, check=True, **kw)


def duration(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", p]).decode())


# ------------------------------------------------------------------ 1. potongan (sama dengan Style 1)
def plan_cuts():
    src_end = C.get("SRC_END", duration(RAW))
    tmp = os.path.join(W, ".tmp")
    os.makedirs(tmp, exist_ok=True)
    wav = os.path.join(tmp, "a16k.wav")
    sh(["ffmpeg", "-v", "error", "-y", "-i", RAW, "-ac", "1", "-ar", "16000", wav])
    w = wave.open(wav)
    pcm = array.array("h", w.readframes(w.getnframes()))
    hop = 320
    db = []
    for i in range(0, len(pcm), hop):
        blk = pcm[i:i + hop]
        rms = math.sqrt(sum(v * v for v in blk) / max(1, len(blk))) / 32768
        db.append(20 * math.log10(rms + 1e-9))
    sm = [sorted(db[max(0, i - 2):i + 3])[len(db[max(0, i - 2):i + 3]) // 2] for i in range(len(db))]
    step = hop / 16000
    sil, start = [], None
    for i, v in enumerate(sm + [0]):
        t = i * step
        if v < SILENCE_DB and start is None:
            start = t
        elif v >= SILENCE_DB and start is not None:
            if t - start >= MIN_SIL:
                sil.append((start + PAD, t - PAD))
            start = None
    sil = [(a, min(b, src_end - TAIL)) for a, b in sil if a < src_end - TAIL]
    cuts = sorted([(a, b) for a, b in sil if b > a] + [tuple(r) for r in REMOVE] + [(src_end, 1e9)])
    merged = []
    for a, b in cuts:
        if merged and a <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], b))
        else:
            merged.append((a, b))
    keep, cur = [], 0.0
    for a, b in merged:
        if a - cur > 0.12:
            keep.append((round(cur, 3), round(a, 3)))
        cur = max(cur, b)
    return keep


# ------------------------------------------------------------------ 2. suara bersih
def clean_voice(out):
    chain = "highpass=f=80,lowpass=f=12000"
    if DENOISE:
        if not os.path.exists(RNN):
            os.makedirs(os.path.dirname(RNN), exist_ok=True)
            sh(["curl", "-sSL", "-o", RNN, RNN_URL])
        chain = f"highpass=f=80,arnndn=m={RNN},lowpass=f=12000"
    sh(["ffmpeg", "-v", "error", "-y", "-i", RAW, "-vn", "-af", chain + ",loudnorm=I=-14:TP=-2",
        "-ar", "48000", "-ac", "2", "-c:a", "aac", "-b:a", "192k", out])


def cut_audio(src_audio, keep, out):
    parts = []
    for i, (a, b) in enumerate(keep):
        d = b - a
        parts.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,"
                     f"afade=t=out:st={max(0, d - 0.015):.3f}:d=0.015[a{i}]")
    fc = ";".join(parts) + ";" + "".join(f"[a{i}]" for i in range(len(keep))) + f"concat=n={len(keep)}:v=0:a=1[a]"
    sh(["ffmpeg", "-v", "error", "-y", "-i", src_audio, "-filter_complex", fc, "-map", "[a]", "-ar", "16000", "-ac", "1", out])


# ------------------------------------------------------------------ 3. kecerahan
def mean_luma():
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", RAW, "-vf",
                          "fps=1,scale=270:-1,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-",
                          "-f", "null", "-"], capture_output=True, text=True).stdout
    vals = [float(l.split("=")[1]) for l in out.splitlines() if "YAVG=" in l]
    return sum(vals) / len(vals) if vals else 128.0


def brighten_patch(y):
    if BRIGHTEN is None:
        return None
    if isinstance(BRIGHTEN, dict):
        return {"adjust": BRIGHTEN}
    if y >= DARK_Y:
        return None
    e = max(0.15, min(0.8, (118 - y) / 85))
    return {"adjust": {"exposure": round(e, 2), "shadows": 0.25, "blacks": 0.08}}


def product_photo(out):
    """PHOTO = dict(at=<masa ASAL>, crop=(x, y, w, h) dalam 1080×1920) → PNG gambar produk.
    Atau PHOTO = dict(file="styles/…/gambar.jpg") (dari root repo) → gambar listing owner."""
    P = C["PHOTO"]
    if P.get("file"):
        src = os.path.join(HERE, "..", "..", P["file"])
        sh(["ffmpeg", "-v", "error", "-y", "-i", src, "-frames:v", "1", out])
        return
    x, y, w, h = P["crop"]
    sh(["ffmpeg", "-v", "error", "-y", "-ss", str(P["at"]), "-i", RAW, "-frames:v", "1",
        "-vf", f"scale=1080:1920,crop={w}:{h}:{x}:{y}", out])


# ------------------------------------------------------------------ 4. HTML
FONT_CSS = """
    @font-face { font-family: "S4 Sans"; font-weight: 200 800; font-style: normal; src: url("assets/fonts/PlusJakartaSans-VF.ttf"); }
    @font-face { font-family: "S4 Mono"; font-weight: 500; src: url("assets/fonts/JetBrainsMono-Medium.ttf"); }"""

esc = html.escape


def f2(x):
    return f"{x:.3f}"


def rich(parts):
    """[("teks", hijau?)] atau "teks" → HTML; bahagian hijau dalam <em>."""
    if isinstance(parts, str):
        return esc(parts)
    return "".join(f'<em>{esc(t)}</em>' if g else esc(t) for t, g in parts)


def scene(cid, css, body, js):
    return f"""<template>
  <style>{FONT_CSS}
    #root {{ position: absolute; inset: 0; }}
    em {{ font-style: normal; color: {GREEN}; }}
{css}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="1080" data-height="1920">
{body}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{js}
    window.__timelines["{cid}"] = tl;
  </script>
</template>
"""


def fade_js(sel, a0, a1, fin, fout, extra_from="", extra_to=""):
    js = f'    tl.fromTo("{sel}", {{ opacity: 0{extra_from} }}, {{ opacity: 1{extra_to}, duration: {fin}, ease: "power3.out" }}, {f2(a0)});\n'
    if fout:
        js += f'    tl.to("{sel}", {{ opacity: 0, duration: {fout}, ease: "power2.in" }}, {f2(max(a0 + fin, a1 - fout))});\n'
    return js


TXT_SHADOW = "0 2px 10px rgba(0,0,0,.55), 0 1px 2px rgba(0,0,0,.6)"
# tajuk + kapsyen atas footage: lebih gelap supaya terbaca atas produk putih / latar cerah
FOOT_SHADOW = C.get("TXT_SHADOW", "0 0 5px rgba(0,0,0,.95), 0 2px 16px rgba(0,0,0,.9)")


def build_overlays(end):
    """Hook card + label pil + headline atas."""
    H = C["HOOK"]
    body, js = [], ""
    css = f"""
    .hk {{ position: absolute; left: {H.get('x', 40)}px; top: {H.get('y', 110)}px; padding: 26px 34px 26px 30px; border-radius: 22px;
      background: rgba(62,64,70,.80); box-shadow: 0 10px 30px rgba(0,0,0,.30); }}
    .hk-k {{ font: 500 30px "S4 Sans"; color: rgba(255,255,255,.92); white-space: nowrap; }}
    .hk-t {{ position: relative; display: inline-block; font: 800 112px/1.0 "S4 Sans"; letter-spacing: -3px; color: #fff; margin: 4px 0 10px; }}
    .hk-u {{ position: absolute; left: 0; bottom: -6px; height: 7px; width: 100%; border-radius: 4px; background: {GREEN}; transform-origin: 0 50%; }}
    .hk-s {{ font: 700 32px "S4 Sans"; color: #fff; white-space: nowrap; }}
    .lab {{ position: absolute; left: 44px; top: {C.get('LABEL_Y', 70)}px; height: 44px; padding: 0 18px 0 16px; border-radius: 22px;
      background: rgba(20,24,30,.82); display: flex; align-items: center; gap: 12px; font: 500 24px "S4 Mono"; letter-spacing: 3px;
      color: #fff; white-space: nowrap; }}
    .lab i {{ width: 10px; height: 10px; border-radius: 5px; background: {GREEN}; }}
    .hl {{ position: absolute; left: 0; width: 1080px; top: {HEAD_Y - 60}px; height: 120px; display: flex; justify-content: center;
      align-items: center; font: 800 {C.get('HEAD_PX', 84)}px "S4 Sans"; letter-spacing: -2px; color: #fff; white-space: nowrap; text-shadow: {FOOT_SHADOW}; }}"""
    # hook
    sub_html = " ".join(f'<span id="hk-s{i}">{rich(p)}</span>' for i, (p, _) in enumerate(H["sub"]))
    body.append(f'    <div id="hk" class="clip" data-start="0" data-duration="{f2(H["end"])}">'
                f'<div class="hk" id="hk-c"><div class="hk-k" id="hk-k">{esc(H["kicker"])}</div>'
                f'<div class="hk-t" id="hk-t">{esc(H["title"])}<div class="hk-u" id="hk-u"></div></div>'
                f'<div class="hk-s">{sub_html}</div></div></div>')
    js += fade_js("#hk-c", 0, H["end"], 0.3, 0.25, ", y: -20", ", y: 0")
    js += f'    tl.fromTo("#hk-t", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.25, ease: "power3.out" }}, {f2(H.get("title_at", 0.3))});\n'
    js += f'    tl.fromTo("#hk-u", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.35, ease: "power2.out" }}, {f2(H.get("title_at", 0.3) + 0.15)});\n'
    for i, (_, at) in enumerate(H["sub"]):
        js += f'    tl.fromTo("#hk-s{i}", {{ opacity: 0, y: 8 }}, {{ opacity: 1, y: 0, duration: 0.2, ease: "power3.out" }}, {f2(at)});\n'
    for i, (a0, a1, text) in enumerate(C.get("LABELS", [])):
        body.append(f'    <div id="lb{i}" class="clip" data-start="{f2(a0)}" data-duration="{f2(a1 - a0)}">'
                    f'<div class="lab" id="lb{i}-in"><i></i>{esc(text.upper())}</div></div>')
        js += fade_js(f"#lb{i}-in", a0, a1, 0.2, 0.15, ", x: -16", ", x: 0")
    for i, (a0, a1, parts) in enumerate(C.get("HEADLINES", [])):
        body.append(f'    <div id="hl{i}" class="clip" data-start="{f2(a0)}" data-duration="{f2(a1 - a0)}">'
                    f'<div class="hl"><span id="hl{i}-in" style="white-space:pre">{rich(parts)}</span></div></div>')
        js += fade_js(f"#hl{i}-in", a0, a1, 0.18, 0.12, ", y: 18, scale: 0.96", ", y: 0, scale: 1")
    return scene("overlays", css, "\n".join(body), js)


def build_captions(caps, panels):
    body, js = [], ""
    css = f"""
    .cap {{ position: absolute; left: 0; width: 1080px; height: 90px; display: flex; justify-content: center;
      align-items: center; gap: 0.28em; font: 700 52px "S4 Sans"; white-space: nowrap; }}
    .cw {{ display: inline-block; color: #fff; text-shadow: {FOOT_SHADOW}; }}
    .cw.hi {{ color: {GREEN}; }}"""
    if CAPTION_PILL:
        css += """
    .cap { width: max-content; left: 50%; transform: translateX(-50%); padding: 0 34px; border-radius: 24px;
      background: rgba(20,24,30,.78); }"""
    for i, (g_end, words) in enumerate(caps):
        g0 = words[0][1]
        nxt = caps[i + 1][1][0][1] if i + 1 < len(caps) else 1e9
        g1 = min(g_end, nxt)
        in_panel = any(p["start"] - 0.05 <= g0 < p["end"] for p in panels)
        y = (CAPTION_Y_PANEL if in_panel else CAPTION_Y) - 45
        spans = " ".join(f'<span class="cw{" hi" if hi else ""}" id="cp{i}w{j}">{esc(w)}</span>'
                         for j, (w, ws, hi) in enumerate(words))
        body.append(f'    <div id="cp{i}" class="clip cap" style="top:{y}px" data-start="{f2(g0)}" data-duration="{f2(g1 - g0)}">{spans}</div>')
        for j, (w, ws, hi) in enumerate(words):
            js += (f'    tl.fromTo("#cp{i}w{j}", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.14, ease: "power3.out" }}, '
                   f'{f2(max(g0, ws))});\n')
    if not body:
        body.append('    <div id="cp-none" class="clip" data-start="0" data-duration="0.1"></div>')
    return scene("captions", css, "\n".join(body), js)


def build_cta(cta, end):
    t0 = cta["at"]
    s1, s2, s2_at, s3 = (.12, .66, 58, .80) if CTA_DARK else (.05, .45, 62, .70)
    css = f"""
    .shade {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,.10) 0%, rgba(0,0,0,{s1}) 40%,
      rgba(0,0,0,{s2}) {s2_at}%, rgba(0,0,0,{s3}) 100%); }}
    .ph {{ position: absolute; right: {cta.get('photo_right', 40)}px; top: {cta.get('photo_y', 680)}px; width: {cta.get('photo_w', 340)}px; height: {cta.get('photo_h', 255)}px; border-radius: 20px; overflow: hidden;
      border: 4px solid rgba(255,255,255,.9); box-shadow: 0 18px 40px rgba(0,0,0,.45); transform: rotate(3deg); }}
    .ph img {{ width: 100%; height: 100%; object-fit: cover; }}
    .blk {{ position: absolute; left: 60px; top: {cta.get('y', 1150)}px; width: 960px; }}
    .ck {{ font: italic 800 40px "S4 Sans"; color: {GREEN}; letter-spacing: 1px; }}
    .cn {{ font: 800 92px/0.98 "S4 Sans"; letter-spacing: -2px; color: #fff; text-shadow: {TXT_SHADOW}; }}
    .cd {{ margin-top: 16px; font: 700 38px/1.3 "S4 Sans"; color: #fff; text-shadow: {TXT_SHADOW}; }}
    .cb {{ display: inline-flex; align-items: center; gap: 14px; margin-top: 26px; height: 84px; padding: 0 38px; border-radius: 42px;
      background: {YELLOW}; font: 800 38px "S4 Sans"; color: #16161a; box-shadow: 0 8px 24px rgba(0,0,0,.35); }}
    .cb svg {{ width: 38px; height: 38px; }}"""
    bag = ('<svg viewBox="0 0 24 24" fill="none" stroke="#16161a" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">'
           '<path d="M5 8h14l-1.2 12H6.2z"/><path d="M9 10V6.5a3 3 0 0 1 6 0V10"/></svg>')
    name = "".join(f'<div id="ct-n{i}">{rich(p)}</div>' for i, p in enumerate(cta["name"]))
    body = [f'    <div id="ct" class="clip" data-start="{f2(t0)}" data-duration="{f2(end - t0)}">',
            '      <div class="shade" id="ct-sh"></div>',
            '      <div class="ph" id="ct-ph"><img src="assets/product.png" alt=""></div>',
            f'      <div class="blk"><div class="ck" id="ct-k">{esc(cta["kicker"])}</div><div class="cn">{name}</div>'
            f'<div class="cd" id="ct-d">{rich(cta["desc"])}</div>'
            f'<div class="cb" id="ct-b">{bag}<span>{esc(cta["button"])}</span></div></div>',
            "    </div>"]
    js = f'    tl.fromTo("#ct-sh", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4, ease: "power2.out" }}, {f2(t0)});\n'
    js += f'    tl.fromTo("#ct-ph", {{ opacity: 0, y: -40, rotation: 8 }}, {{ opacity: 1, y: 0, rotation: 3, duration: 0.45, ease: "back.out(1.6)" }}, {f2(t0 + 0.05)});\n'
    steps = ["#ct-k"] + [f"#ct-n{i}" for i in range(len(cta["name"]))] + ["#ct-d"]
    for k, s in enumerate(steps):
        js += f'    tl.fromTo("{s}", {{ opacity: 0, x: -24 }}, {{ opacity: 1, x: 0, duration: 0.25, ease: "power3.out" }}, {f2(t0 + 0.1 + 0.1 * k)});\n'
    bt = cta.get("button_at", t0 + 0.6)
    js += f'    tl.fromTo("#ct-b", {{ opacity: 0, scale: 0.7 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }}, {f2(bt)});\n'
    js += f'    tl.to("#ct-b", {{ scale: 1.06, duration: 0.35, ease: "sine.inOut", yoyo: true, repeat: {max(0, int((end - bt - 0.4) / 0.35) - 1)} }}, {f2(bt + 0.4)});\n'
    return scene("cta", css, "\n".join(body), js)


def panel_html(i, p, keep):
    """Panel navy skrin penuh (dalam index – PiP perlu salinan video)."""
    p0, p1 = p["start"], p["end"]
    d = p1 - p0
    items = "".join(f'<div class="pi" id="p{i}i{k}"><span class="pn">{esc(num)}</span><span class="pt">{rich(txt)}</span>'
                    f'<span class="pl" id="p{i}l{k}"></span></div>' for k, (at, num, txt) in enumerate(p["items"]))
    vids, at = [], 0.0
    for j, (a, b) in enumerate(keep):
        s, e = at, at + (b - a)
        lo, hi = max(s, p0), min(e, p1)
        if hi - lo > 0.02:
            vids.append(f'          <video id="p{i}v{j}" class="clip pv" src="src.mp4" muted playsinline data-start="{f2(lo)}" '
                        f'data-media-start="{a + (lo - s):.3f}" data-duration="{f2(hi - lo)}" data-track-index="{21 + i}"></video>')
        at = e
    html_ = f"""      <div id="pn{i}" class="panel" style="opacity:0">
        <div class="pbg"></div>
        <div class="plab" id="p{i}lab"><i></i>{esc(p['label'].upper())}</div>
        <div class="ptt" id="p{i}t"><div>{rich(p['title'][0])}</div><div><em>{rich(p['title'][1])}</em></div></div>
        <div class="plist">{items}</div>
        <div class="pph" id="p{i}ph"><img src="assets/product.png" alt=""></div>
        <div class="ppip" id="p{i}pip">
{chr(10).join(vids)}
        </div>
      </div>"""
    js = f'      tl.fromTo("#pn{i}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25, ease: "power2.out" }}, {f2(p0)});\n'
    js += f'      tl.to("#pn{i}", {{ opacity: 0, duration: 0.2, ease: "power2.in" }}, {f2(p1 - 0.2)});\n'
    js += f'      tl.fromTo("#p{i}lab", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.25 }}, {f2(p0 + 0.1)});\n'
    js += f'      tl.fromTo("#p{i}t", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }}, {f2(p0 + 0.15)});\n'
    js += f'      tl.fromTo("#p{i}ph", {{ opacity: 0, x: -60, rotation: -14 }}, {{ opacity: 1, x: 0, rotation: -6, duration: 0.45, ease: "back.out(1.5)" }}, {f2(p0 + 0.25)});\n'
    js += f'      tl.fromTo("#p{i}pip", {{ opacity: 0, y: 60 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, {f2(p0 + 0.3)});\n'
    for k, (at_, num, txt) in enumerate(p["items"]):
        js += f'      tl.fromTo("#p{i}i{k}", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.22, ease: "power3.out" }}, {f2(at_)});\n'
        js += f'      tl.fromTo("#p{i}l{k}", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.35, ease: "power2.out" }}, {f2(at_ + 0.1)});\n'
    return html_, js


PANEL_CSS = f"""
      .panel {{ position: absolute; inset: 0; z-index: 8; overflow: hidden; }}
      .pbg {{ position: absolute; inset: 0; background: linear-gradient(180deg, {NAVY_TOP} 0%, #0B111C 55%, {NAVY_BOT} 100%); }}
      .plab {{ position: absolute; left: 70px; top: 120px; display: flex; align-items: center; gap: 12px; font: 500 22px "S4 Mono";
        letter-spacing: 5px; color: rgba(255,255,255,.75); }}
      .plab i {{ width: 9px; height: 9px; border-radius: 5px; background: {GREEN}; }}
      .ptt {{ position: absolute; left: 66px; top: 170px; font: 800 104px/1.0 "S4 Sans"; letter-spacing: -3px; color: #fff; }}
      .ptt em {{ font-style: normal; color: {GREEN}; }}
      .plist {{ position: absolute; left: 70px; top: 420px; }}
      .pi {{ display: flex; align-items: center; height: 70px; gap: 26px; white-space: nowrap; }}
      .pn {{ font: 500 24px "S4 Mono"; color: {GREEN}; }}
      .pt {{ font: 600 40px "S4 Sans"; color: #fff; }}
      .pt em {{ font-style: normal; color: {GREEN}; }}
      .pl {{ display: block; width: 110px; height: 3px; background: {GREEN}; transform-origin: 0 50%; }}
      .pph {{ position: absolute; left: 30px; top: 1000px; width: 500px; height: 380px; border-radius: 22px; overflow: hidden;
        border: 3px solid rgba(255,255,255,.85); box-shadow: 0 20px 50px rgba(0,0,0,.6); transform: rotate(-6deg); }}
      .pph img {{ width: 100%; height: 100%; object-fit: cover; }}
      .ppip {{ position: absolute; left: 610px; top: 820px; width: 420px; height: 746px; border-radius: 28px; overflow: hidden;
        box-shadow: 0 20px 50px rgba(0,0,0,.6); }}
      .pv {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}"""


def sfx_events(end):
    if not C.get("SFX", True):
        return []
    H, CTA = C["HOOK"], C["CTA"]
    wh = C.get("SFX_WHOOSH", "whoosh")
    ev = [(0.0, wh, 0.5), (H.get("title_at", 0.3), "pop", 0.5)]
    ev += [(at, "pop", 0.4) for _, at in H["sub"]]
    ev += [(a0, "pop", 0.5) for a0, *_ in C.get("LABELS", [])]
    ev += [(a0, wh, 0.42) for a0, *_ in C.get("HEADLINES", [])]
    for p in C.get("PANELS", []):
        ev += [(p["start"], wh, 0.55)] + [(at, "click", 0.6) for at, *_ in p["items"]]
    ev += [(CTA["at"], wh, 0.5), (CTA.get("button_at", CTA["at"] + 0.6), "ding", 0.5)]
    ev += [tuple(e) for e in C.get("EXTRA_SFX", [])]
    # SFX_QUIET = [(mula, tamat)]: ayat penting → tiada SFX bermula di situ
    quiet = C.get("SFX_QUIET", [])
    ev = [e for e in ev if not any(q0 <= e[0] < q1 for q0, q1 in quiet)]
    ev = sorted((max(0.0, t), n, v) for t, n, v in ev if t < end)
    out = []   # buang SFX yang terlalu rapat (< 0.12 s)
    for e in ev:
        if out and e[0] - out[-1][0] < 0.12:
            continue
        out.append(e)
    return out


SFX_DUR = {}


def video_start(a, d):
    """Mula gambar bagi segmen yang bermula pada masa ASAL a (VIDEO_AT), kalau tiada → sama dengan audio."""
    for k, v in VIDEO_AT.items():
        if abs(k - a) < 0.015:
            if v < 0 or v + d > duration(RAW):
                sys.exit(f"VIDEO_AT {k}: gambar {v}–{v + d:.2f} di luar video")
            return v
    return a


def shade_html():
    """SHADE: jalur gelap lembut di belakang tajuk (HEAD_Y) dan kapsyen (CAPTION_Y).
    Hilang pada SHADE_END (pilihan, masa SELEPAS potong) atau mula CTA."""
    if not SHADE:
        return "", ""
    c = lambda o: f"rgba(5,9,15,{o})"
    h, k = HEAD_Y, CAPTION_Y
    if h < 400:
        head = f"linear-gradient(to bottom,{c(.78)} 0,{c(.62)} {h + 95}px,{c(0)} {h + 315}px)"
    else:
        head = f"linear-gradient(to bottom,{c(0)} {h - 120}px,{c(.55)} {h - 10}px,{c(.55)} {h + 110}px,{c(0)} {h + 250}px)"
    cap = f"linear-gradient(to bottom,{c(0)} {k - 120}px,{c(.5)} {k - 10}px,{c(.5)} {k + 80}px,{c(0)} {k + 220}px)"
    return (f'\n        <div id="shade" style="position:absolute;inset:0;background:{head},{cap}"></div>',
            f'      tl.to("#shade", {{ opacity: 0, duration: 0.3 }}, {C.get("SHADE_END", C["CTA"]["at"])});\n')


def build_index(keep, end):
    lost = [k for k in VIDEO_AT if not any(abs(k - a) < 0.015 for a, _ in keep)]
    if lost:
        sys.exit(f"VIDEO_AT: tiada segmen yang bermula pada {lost} – lihat senarai keep (--plan)")
    shade, shade_js = shade_html()
    segs, auds, at = [], [], 0.0
    for i, (a, b) in enumerate(keep):
        d = round(b - a, 3)
        punch = i % 2 == 1 and PUNCH != 1.0
        style = f' style="transform:scale({PUNCH});transform-origin:50% {PUNCH_Y * 100:.0f}%"' if punch else ""
        segs.append(f'        <video id="seg{i}" class="clip seg" src="src.mp4" muted playsinline data-start="{f2(at)}" '
                    f'data-media-start="{video_start(a, d)}" data-duration="{d}" data-track-index="0"{style}></video>')
        last = i == len(keep) - 1
        auds.append(f'      <audio id="vo{i}" src="voice.m4a" data-start="{f2(at)}" data-media-start="{a}" data-duration="{d}" '
                    f'data-volume="1" data-fade-in="0.015" data-fade-out="{0.4 if last else 0.015}" data-track-index="1"></audio>')
        at += d
    sfx, lanes = [], []
    for k, (t, name, vol) in enumerate(sfx_events(end)):
        dur = SFX_DUR[name]
        lane = next((j for j, e in enumerate(lanes) if e <= t), None)
        if lane is None:
            lanes.append(0)
            lane = len(lanes) - 1
        lanes[lane] = t + dur
        sfx.append(f'      <audio id="sfx{k}-{name}" src="assets/sfx/{name}.wav" data-start="{f2(t)}" '
                   f'data-duration="{min(dur, end - t):.3f}" data-volume="{vol}" data-track-index="{6 + lane}"></audio>')
    panels, pjs = [], ""
    for i, p in enumerate(C.get("PANELS", [])):
        h, j = panel_html(i, p, keep)
        panels.append(h)
        pjs += j
    hosts = [("overlays", 2), ("cta", 3), ("captions", 4)]
    host_html = "\n".join(
        f'      <div id="{h}" data-composition-id="{h}" data-composition-src="compositions/{h}.html" data-start="0" '
        f'data-duration="{f2(end)}" data-track-index="{ti}" data-track-kind="{"captions" if h == "captions" else "graphics"}" '
        f'data-width="1080" data-height="1920" style="z-index:{10 + n}"></div>'
        for n, (h, ti) in enumerate(hosts))
    return f"""<!doctype html>
<html lang="ms">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>{FONT_CSS}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #bg {{ position: absolute; inset: 0; z-index: 1; overflow: hidden; }}
      .seg {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
{PANEL_CSS}
    </style>
  </head>
  <body>
    <!-- Style 4 (HyperFrames) – dijana oleh styles/style-4/build.py. Jangan edit tangan; ubah config projek dan bina semula. -->
    <div id="root" data-composition-id="main" data-start="0" data-duration="{f2(end)}" data-width="1080" data-height="1920">
      <div id="bg">
{chr(10).join(segs)}{shade}
      </div>
{chr(10).join(panels)}
{host_html}
      <!-- suara utama sahaja (bunyi latar dibuang, −14 LUFS) -->
{chr(10).join(auds)}
      <!-- sound effect -->
{chr(10).join(sfx)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      tl.fromTo("#bg", {{ scale: 1 }}, {{ scale: {1 + ZOOM}, duration: {f2(end)}, ease: "none" }}, 0);
{pjs}{shade_js}      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""


def main():
    os.makedirs(W, exist_ok=True)
    keep = plan_cuts()
    end = round(sum(b - a for a, b in keep), 3)
    print(f"# {len(keep)} segmen, END = {end:.2f}s")
    for a, b in keep:
        print(f"   keep {a:6.2f} - {b:6.2f}")
    if C.get("END") and abs(C["END"] - end) > 0.05:
        print(f"! END dalam config ({C['END']}) lain daripada potongan ({end:.2f}) – kemas kini config.")
    if "--plan" in sys.argv:
        return
    voice = os.path.join(W, "voice.m4a")
    clean_voice(voice)
    if "--cut-audio" in sys.argv:
        out = sys.argv[sys.argv.index("--cut-audio") + 1]
        cut_audio(voice, keep, out)
        json.dump(keep, open(out + ".keep.json", "w"))
        print("->", out, "+", out + ".keep.json")
        return
    shutil.copyfile(RAW, os.path.join(W, "src.mp4"))
    for d in ("fonts", "sfx"):
        os.makedirs(os.path.join(W, "assets", d), exist_ok=True)
    for f in os.listdir(os.path.join(HERE, "fonts")):
        if f.endswith((".otf", ".ttf")):
            shutil.copyfile(os.path.join(HERE, "fonts", f), os.path.join(W, "assets", "fonts", f))
    for f in os.listdir(os.path.join(HERE, "sfx")):
        shutil.copyfile(os.path.join(HERE, "sfx", f), os.path.join(W, "assets", "sfx", f))
        SFX_DUR[f[:-4]] = duration(os.path.join(HERE, "sfx", f))
    product_photo(os.path.join(W, "assets", "product.png"))
    y = mean_luma()
    patch = brighten_patch(y)
    print(f"# kecerahan purata YAVG={y:.0f}" + (f" → dicerahkan {json.dumps(patch)}" if patch else " (ok)"))
    comp = os.path.join(W, "compositions")
    os.makedirs(comp, exist_ok=True)
    panels = C.get("PANELS", [])
    files = {
        "overlays": build_overlays(end),
        "captions": build_captions([c for c in C.get("CAPTIONS", []) if c[1][0][1] < C["CTA"]["at"]], panels),
        "cta": build_cta(C["CTA"], end),
    }
    for k, v in files.items():
        open(os.path.join(comp, k + ".html"), "w").write(v)
    open(os.path.join(W, "index.html"), "w").write(build_index(keep, end))
    name = os.path.splitext(os.path.basename(PROJ))[0]
    json.dump({"name": f"style4-{name}", "private": True, "type": "module"}, open(os.path.join(W, "package.json"), "w"))
    json.dump({"id": f"style4-{name}", "name": name}, open(os.path.join(W, "meta.json"), "w"))
    if patch:
        sh(["node", CLI, "media-treatment", "--project", W, "--selector", ".seg, .pv", "--grading", json.dumps(patch),
            "--apply", "--json"], stdout=subprocess.DEVNULL)
    print("->", W, "(seterusnya: hyperframes check / snapshot / render dalam folder ini)")


main()
