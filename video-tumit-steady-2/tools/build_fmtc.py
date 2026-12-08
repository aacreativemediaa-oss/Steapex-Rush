# Format C (finished video, overlay only): hook + pills + illustrations + SFX over an untouched source.
import sys, json, os
P = sys.argv[1]
TOTAL = 36.333
SRC_LUFS = -29.9

CSS = '''    @font-face { font-family: "Anton"; src: url("assets/fonts/Anton-Regular.ttf") format("truetype"); font-weight: 400; font-style: normal; }
    #root { position: absolute; inset: 0; overflow: visible; font-family: "Montserrat", sans-serif; color: #fff;
      --pink: #ff2e7e; --neon: #c6ff00; --yellow: #ffd400; --red: #ff3b30; --orange: #ff8a00; --ink: #111; }
    .c { position: absolute; left: 0; width: 1080px; text-align: center; }
    /* Hook (Format C): chip 30px, headline 75px two lines (neon / white, 6px black stroke), sub 40px on slanted pink block */
    .chip { display: inline-block; background: var(--yellow); color: var(--ink); font-family: "Montserrat"; font-weight: 900; font-size: 30px;
      padding: 6px 18px 8px; border: 4px solid #000; border-radius: 12px; letter-spacing: .02em; }
    .hl1, .hl2 { display: block; font-family: "Anton"; font-size: 75px; line-height: 1.08; text-transform: uppercase;
      -webkit-text-stroke: 6px #000; paint-order: stroke fill; }
    .hl1 { color: var(--neon); }
    .hl2 { color: #fff; }
    .subb { display: inline-block; background: var(--pink); transform: skewX(-10deg); border: 4px solid #000; border-radius: 10px; padding: 8px 26px 10px; }
    .subb span { display: inline-block; transform: skewX(10deg); font-family: "Montserrat"; font-weight: 900; font-size: 40px; color: #fff; }
    /* Pills: user override 30px, centred on screen; Montserrat Black, 4px black outline, icon in a circle */
    .pill { display: inline-flex; align-items: center; gap: 10px; font-family: "Montserrat"; font-weight: 900; font-size: 30px; line-height: 1.1;
      padding: 7px 20px 8px 8px; border: 4px solid #000; border-radius: 40px; box-shadow: 0 6px 18px rgba(0,0,0,.35); white-space: nowrap; }
    .pill svg { width: 36px; height: 36px; flex: none; }
    .pill.g { background: var(--neon); color: var(--ink); }
    .pill.y { background: var(--yellow); color: var(--ink); }
    .pill.k { background: var(--pink); color: #fff; }
    .pill.r { background: var(--red); color: #fff; }
    .pill.w { background: #fff; color: var(--ink); }
    .row1 { top: 900px; } .row2 { top: 970px; } .row3 { top: 1040px; }
    .ill { top: 730px; height: 150px; }
    .ill svg { display: block; margin: 0 auto; overflow: visible; }'''

ICON = {
 "ok": '<svg viewBox="0 0 36 36"><circle cx="18" cy="18" r="17" fill="#111"/><path d="M10 18.5l5 5 11-11" fill="none" stroke="#c6ff00" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 "x": '<svg viewBox="0 0 36 36"><circle cx="18" cy="18" r="17" fill="#fff"/><path d="M12 12l12 12M24 12L12 24" stroke="#ff3b30" stroke-width="4" stroke-linecap="round"/></svg>',
 "star": '<svg viewBox="0 0 36 36"><circle cx="18" cy="18" r="17" fill="#111"/><path d="M18 8l3 6.4 7 .9-5.1 4.8 1.3 6.9L18 23.6 11.8 27l1.3-6.9L8 15.3l7-.9z" fill="#fff"/></svg>',
 "clock": '<svg viewBox="0 0 36 36"><circle cx="18" cy="18" r="17" fill="#111"/><circle cx="18" cy="18" r="10" fill="none" stroke="#fff" stroke-width="3"/><path d="M18 12v6l4 3" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/></svg>',
 "tag": '<svg viewBox="0 0 36 36"><circle cx="18" cy="18" r="17" fill="#111"/><path d="M9 17V9h8l10 10-8 8z" fill="#ffd400"/><circle cx="13" cy="13" r="2" fill="#111"/></svg>',
 "bag": '<svg viewBox="0 0 36 36"><circle cx="18" cy="18" r="17" fill="#111"/><path d="M10 14h16l-2 13H12z" fill="#ffd400"/><path d="M14 14v-2a4 4 0 0 1 8 0v2" fill="none" stroke="#ffd400" stroke-width="2.5"/></svg>',
 "cart": '<svg viewBox="0 0 36 36"><circle cx="18" cy="18" r="17" fill="#111"/><path d="M8 10h4l3 11h10l2-8H13" fill="none" stroke="#fff" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><circle cx="16" cy="25" r="2" fill="#fff"/><circle cx="24" cy="25" r="2" fill="#fff"/></svg>',
}

def pill(pid, cls, icon, text):
    return f'<span id="{pid}" class="pill {cls}">{ICON[icon]}{text}</span>'

ILL = {
 # dumbbell crossed out
 "dumbbell": '''<svg width="260" height="150" viewBox="0 0 260 150"><g fill="#fff" stroke="#000" stroke-width="5"><rect x="30" y="45" width="26" height="60" rx="7"/><rect x="58" y="30" width="30" height="90" rx="8"/>
   <rect x="172" y="30" width="30" height="90" rx="8"/><rect x="204" y="45" width="26" height="60" rx="7"/><rect x="88" y="66" width="84" height="18" rx="5"/></g>
   <g id="ILLID-x" stroke="#ff3b30" stroke-width="16" stroke-linecap="round"><path d="M60 15l140 120M200 15L60 135"/></g></svg>''',
 # person walking
 "walk": '''<svg width="150" height="150" viewBox="0 0 150 150"><g fill="none" stroke="#000" stroke-width="20" stroke-linecap="round" stroke-linejoin="round">
   <path d="M80 42l-14 38 16 18v36M66 80l-26 10M80 46l22 24 20-4M82 98l-24 36"/></g><circle cx="84" cy="22" r="14" fill="#fff" stroke="#000" stroke-width="5"/>
   <g fill="none" stroke="#c6ff00" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"><path d="M80 42l-14 38 16 18v36M66 80l-26 10M80 46l22 24 20-4M82 98l-24 36"/></g></svg>''',
 # shoe with cushion layers
 "shoe": '''<svg width="280" height="150" viewBox="0 0 280 150"><path d="M30 100c0-28 14-48 38-56l46-12c22 0 32 12 54 16l56 12c24 6 36 18 36 34v6H30z" fill="#fff" stroke="#000" stroke-width="5"/>
   <rect id="ILLID-c1" x="26" y="104" width="240" height="16" rx="8" fill="#c6ff00" stroke="#000" stroke-width="4"/>
   <rect id="ILLID-c2" x="26" y="122" width="240" height="16" rx="8" fill="#ff2e7e" stroke="#000" stroke-width="4"/></svg>''',
 # impact absorbed
 "impact": '''<svg width="420" height="150" viewBox="0 0 420 150"><g id="ILLID-ar" fill="none" stroke="#000" stroke-width="16" stroke-linecap="round" stroke-linejoin="round">
   <path d="M150 0v44M136 30l14 16 14-16"/><path d="M210 0v44M196 30l14 16 14-16"/><path d="M270 0v44M256 30l14 16 14-16"/></g>
   <g id="ILLID-ar2" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round">
   <path d="M150 0v44M136 30l14 16 14-16"/><path d="M210 0v44M196 30l14 16 14-16"/><path d="M270 0v44M256 30l14 16 14-16"/></g>
   <ellipse id="ILLID-r1" opacity="0" cx="210" cy="110" rx="50" ry="12" fill="none" stroke="#c6ff00" stroke-width="7"/>
   <ellipse id="ILLID-r2" opacity="0" cx="210" cy="110" rx="50" ry="12" fill="none" stroke="#c6ff00" stroke-width="6"/>
   <ellipse id="ILLID-r3" opacity="0" cx="210" cy="110" rx="50" ry="12" fill="none" stroke="#c6ff00" stroke-width="5"/></svg>''',
 # airflow
 "wind": '''<svg width="300" height="150" viewBox="0 0 300 120"><g fill="none" stroke="#000" stroke-width="16" stroke-linecap="round">
   <path id="ILLID-b1" d="M10 34h170a22 22 0 1 0-22-22"/><path id="ILLID-b2" d="M10 64h230a20 20 0 1 1-20 20"/><path id="ILLID-b3" d="M10 94h120"/></g>
   <g fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round"><path id="ILLID-w1" d="M10 34h170a22 22 0 1 0-22-22"/><path id="ILLID-w2" d="M10 64h230a20 20 0 1 1-20 20"/><path id="ILLID-w3" d="M10 94h120"/></g></svg>''',
 # sun to moon
 "sunmoon": '''<svg width="300" height="150" viewBox="0 0 300 150"><g id="ILLID-sun"><circle cx="80" cy="75" r="34" fill="#ffd400" stroke="#000" stroke-width="5"/>
   <g stroke="#000" stroke-width="7" stroke-linecap="round"><path d="M80 18v12M80 120v12M23 75h12M125 75h12M40 35l9 9M111 106l9 9M40 115l9-9M111 44l9-9"/></g></g>
   <path id="ILLID-arw" d="M140 75h40M168 62l14 13-14 13" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
   <path id="ILLID-moon" d="M246 38a40 40 0 1 0 22 70 32 32 0 1 1-22-70z" fill="#fff" stroke="#000" stroke-width="5"/></svg>''',
 # promo sparkles
 "sparkle": '''<svg width="420" height="150" viewBox="0 0 420 150"><g fill="#ffd400" stroke="#000" stroke-width="4" stroke-linejoin="round">
   <path id="ILLID-s1" d="M80 40l9 26 26 9-26 9-9 26-9-26-26-9 26-9z"/><path id="ILLID-s2" d="M330 20l7 19 19 7-19 7-7 19-7-19-19-7 19-7z"/>
   <path id="ILLID-s3" d="M210 70l10 28 28 10-28 10-10 28-10-28-28-10 28-10z"/><path id="ILLID-s4" d="M350 100l5 13 13 5-13 5-5 13-5-13-13-5 13-5z"/></g></svg>''',
 # yellow arrow down
 "arrow": '''<svg width="110" height="170" viewBox="0 0 110 170"><path d="M55 8v130M18 100l37 40 37-40" fill="none" stroke="#000" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/>
   <path d="M55 8v130M18 100l37 40 37-40" fill="none" stroke="#ffd400" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/></svg>''',
}

def scene(sid, start, dur, body, script):
    html = f'''<template>
  <style>
{CSS}
  </style>
  <div id="root" data-composition-id="{sid}" data-width="1080" data-height="1920">
{body}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{script}
    window.__timelines["{sid}"] = tl;
  </script>
</template>
'''
    open(f"{P}/compositions/{sid}.html", "w").write(html)
    return (sid, start, dur)

POP_IN = '{{ opacity: 0, scale: 0.5 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }}'
def pin(sel, t):  # pill pop-in
    return f'    tl.fromTo("{sel}", {{ opacity: 0, scale: 0.5 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }}, {t});\n'
def out(sels, t):
    lst = ", ".join(f'"{s}"' for s in sels)
    return f'    tl.to([{lst}], {{ opacity: 0, filter: "blur(8px)", duration: 0.15, ease: "power2.in" }}, {t});\n'
def ill(sid, key, extra_id=None):
    return ILL[key].replace("ILLID", sid)

scenes = []
sfx = []  # (name, abs_time)

# 1 HOOK 0–6.24 (VO sentence 1). Chip + 2-line headline on frame 0; sub on "start dengan" 4.82
s = "hook"
body = f'''    <div id="{s}-chipw" class="c" style="top:300px"><span id="{s}-chip" class="chip">TAHUN 2027 NI!</span></div>
    <div id="{s}-hl" class="c" style="top:372px"><span class="hl1">PLUS SIZE</span><span class="hl2">NAK START BERSENAM?</span></div>
    <div id="{s}-subw" class="c" style="top:570px"><span id="{s}-sub" class="subb"><span>START DENGAN LATIHAN RINGAN!</span></span></div>'''
js = f'''    tl.fromTo("#{s}-hl", {{ scale: 1.12 }}, {{ scale: 1, duration: 0.4, ease: "expo.out" }}, 0);
    [[16, -8], [-12, 7], [9, 9], [-6, -5], [4, 3], [-2, -1], [0, 0]].forEach(([x, y], i) => tl.to("#{s}-hl", {{ x, y, duration: 0.05, ease: "none" }}, 0.03 + i * 0.05));
    tl.fromTo("#{s}-chip", {{ opacity: 0, y: -14 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power4.out" }}, 0.15);
    tl.fromTo("#{s}-sub", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(1.8)" }}, 4.82);
''' + out([f"#{s}-chipw", f"#{s}-hl", f"#{s}-subw"], 6.06)
scenes.append(scene(s, 0, 6.24, body, js)); sfx += [("impact", 0.0), ("pop", 4.82)]

# 2 "Tak perlu yang heavy-heavy macam kat gym tu" 6.24–8.24
s = "gym"; st = 6.24
body = f'''    <div id="{s}-ill" class="c ill" style="left:-270px">{ill(s, "dumbbell")}</div>
    <div id="{s}-r1" class="c row1">{pill(f"{s}-p1", "r", "x", "Tak perlu heavy macam gym")}</div>'''
js = f'''    tl.fromTo("#{s}-ill", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power4.out" }}, 0.26);
    tl.fromTo("#{s}-x", {{ scale: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, duration: 0.25, ease: "back.out(2.5)" }}, 0.34);
''' + pin(f"#{s}-p1", 0.34) + out([f"#{s}-ill", f"#{s}-r1"], 1.84)
scenes.append(scene(s, st, 2.0, body, js)); sfx += [("pop", st + 0.34)]

# 3 briskwalk / otot peha / sekitar lutut 8.24–14.30
s = "walk"; st = 8.24
body = f'''    <div id="{s}-ill" class="c ill">{ill(s, "walk")}</div>
    <div id="{s}-r1" class="c row1">{pill(f"{s}-p1", "g", "ok", "Mula dengan briskwalk")}</div>
    <div id="{s}-r2" class="c row2">{pill(f"{s}-p2", "g", "ok", "Kuatkan otot peha")}</div>
    <div id="{s}-r3" class="c row3">{pill(f"{s}-p3", "g", "ok", "Sekitar lutut")}</div>'''
js = f'''    tl.fromTo("#{s}-ill", {{ opacity: 0, x: -40 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }}, 2.36);
''' + pin(f"#{s}-p1", 2.36) + pin(f"#{s}-p2", 3.88) + pin(f"#{s}-p3", 4.96) + out([f"#{s}-ill", f"#{s}-r1", f"#{s}-r2", f"#{s}-r3"], 5.88)
scenes.append(scene(s, st, 6.06, body, js)); sfx += [("pop", st + 2.36), ("pop", st + 3.88), ("pop", st + 4.96)]

# 4 paling penting / kasut supportive cushion 14.30–18.16
s = "cush"; st = 14.30
body = f'''    <div id="{s}-ill" class="c ill">{ill(s, "shoe")}</div>
    <div id="{s}-r1" class="c row1">{pill(f"{s}-p1", "w", "star", "Paling penting!")}</div>
    <div id="{s}-r2" class="c row2">{pill(f"{s}-p2", "g", "ok", "Kasut supportive cushion")}</div>'''
js = pin(f"#{s}-p1", 0.38) + f'''    tl.fromTo("#{s}-ill", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power4.out" }}, 2.7);
    tl.fromTo(["#{s}-c1", "#{s}-c2"], {{ scaleY: 0, transformOrigin: "50% 0%" }}, {{ scaleY: 1, duration: 0.3, ease: "back.out(2)", stagger: 0.1 }}, 2.85);
''' + pin(f"#{s}-p2", 2.7) + out([f"#{s}-ill", f"#{s}-r1", f"#{s}-r2"], 3.7)
scenes.append(scene(s, st, 3.86, body, js)); sfx += [("pop", st + 0.38), ("pop", st + 2.7)]

# 5 tapak tebal & padat / serap impact hentakan 18.16–23.34
s = "impact"; st = 18.16
body = f'''    <div id="{s}-ill" class="c ill">{ill(s, "impact")}</div>
    <div id="{s}-r1" class="c row1">{pill(f"{s}-p1", "g", "ok", "Tapak tebal &amp; padat")}</div>
    <div id="{s}-r2" class="c row2">{pill(f"{s}-p2", "g", "ok", "Serap impact hentakan")}</div>'''
js = pin(f"#{s}-p1", 0.54) + f'''    tl.fromTo("#{s}-ill", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 1.92);
    tl.fromTo(["#{s}-ar", "#{s}-ar2"], {{ y: -30 }}, {{ y: 30, duration: 0.35, ease: "power3.in" }}, 1.92);
    [["#{s}-r1", 2.27], ["#{s}-r2", 2.45], ["#{s}-r3", 2.63]].forEach(([q, t]) =>
      tl.fromTo(q, {{ opacity: 0.95, attr: {{ rx: 40, ry: 10 }} }}, {{ opacity: 0, attr: {{ rx: 200, ry: 36 }}, duration: 0.8, ease: "power2.out", immediateRender: false }}, t));
'''.replace(f'"#{s}-r1", 2.27', f'"#{s}-r1x", 2.27') + pin(f"#{s}-p2", 1.92) + out([f"#{s}-ill", f"#{s}-r1", f"#{s}-r2"], 5.0)
# ripple ellipse ids are impact-r1..r3 (from ILL); pill rows are impact-r1/r2 -> rename ellipses to avoid clash
scenes.append(scene(s, st, 5.18, body, js)); sfx += [("pop", st + 0.54), ("pop", st + 1.92)]

# 6 kain breathable / sejuk 23.34–26.38
s = "air"; st = 23.34
body = f'''    <div id="{s}-ill" class="c ill">{ill(s, "wind")}</div>
    <div id="{s}-r1" class="c row1">{pill(f"{s}-p1", "g", "ok", "Kain breathable")}</div>
    <div id="{s}-r2" class="c row2">{pill(f"{s}-p2", "g", "ok", "Sejuk je")}</div>'''
js = f'''    tl.fromTo("#{s}-ill", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 1.92);
    tl.fromTo(["#{s}-b1", "#{s}-w1", "#{s}-b2", "#{s}-w2", "#{s}-b3", "#{s}-w3"], {{ x: -60 }}, {{ x: 0, duration: 0.45, ease: "power3.out", stagger: 0.05 }}, 1.92);
    tl.to(["#{s}-b1", "#{s}-w1", "#{s}-b2", "#{s}-w2", "#{s}-b3", "#{s}-w3"], {{ x: 24, duration: 0.7, ease: "sine.inOut" }}, 2.4);
''' + pin(f"#{s}-p1", 1.92) + pin(f"#{s}-p2", 2.48) + out([f"#{s}-ill", f"#{s}-r1", f"#{s}-r2"], 2.86)
scenes.append(scene(s, st, 3.04, body, js)); sfx += [("pop", st + 1.92), ("pop", st + 2.48)]

# 7 pagi sampai petang / masih selesa 26.38–30.0
s = "day"; st = 26.38
body = f'''    <div id="{s}-ill" class="c ill">{ill(s, "sunmoon")}</div>
    <div id="{s}-r1" class="c row1">{pill(f"{s}-p1", "y", "clock", "Pagi sampai petang")}</div>
    <div id="{s}-r2" class="c row2">{pill(f"{s}-p2", "g", "ok", "Masih selesa")}</div>'''
js = f'''    tl.fromTo("#{s}-sun", {{ opacity: 0, scale: 0.5, transformOrigin: "50% 50%" }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }}, 0.92);
    tl.fromTo("#{s}-arw", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 1.5);
    tl.fromTo("#{s}-moon", {{ opacity: 0, scale: 0.5, transformOrigin: "50% 50%" }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }}, 1.94);
''' + pin(f"#{s}-p1", 0.92) + pin(f"#{s}-p2", 2.84) + out([f"#{s}-ill", f"#{s}-r1", f"#{s}-r2"], 3.44)
scenes.append(scene(s, st, 3.62, body, js)); sfx += [("pop", st + 0.92), ("pop", st + 2.84)]

# 8 harga promo / paling murah tahun ni 30.0–32.9
s = "promo"; st = 30.0
body = f'''    <div id="{s}-ill" class="c ill">{ill(s, "sparkle")}</div>
    <div id="{s}-r1" class="c row1">{pill(f"{s}-p1", "y", "tag", "Tengah promo!")}</div>
    <div id="{s}-r2" class="c row2">{pill(f"{s}-p2", "y", "star", "Paling murah tahun ni!")}</div>'''
js = f'''    tl.fromTo("#{s}-ill", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.15 }}, 0.76);
    [["#{s}-s1", 0.76], ["#{s}-s2", 0.86], ["#{s}-s3", 0.96], ["#{s}-s4", 1.06]].forEach(([q, t]) =>
      tl.fromTo(q, {{ scale: 0, rotation: -40, transformOrigin: "50% 50%" }}, {{ scale: 1, rotation: 0, duration: 0.35, ease: "back.out(3)" }}, t));
    [["#{s}-s1", 1.6], ["#{s}-s3", 1.8], ["#{s}-s2", 2.0], ["#{s}-s4", 2.2]].forEach(([q, t]) => {{
      tl.to(q, {{ scale: 0.75, duration: 0.15, ease: "power2.in" }}, t); tl.to(q, {{ scale: 1, duration: 0.2, ease: "back.out(3)" }}, t + 0.15); }});
''' + pin(f"#{s}-p1", 0.76) + pin(f"#{s}-p2", 1.78) + out([f"#{s}-ill", f"#{s}-r1", f"#{s}-r2"], 2.78)
scenes.append(scene(s, st, 2.9, body, js)); sfx += [("cha-ching", st + 0.69), ("pop", st + 1.78)]

# 9 CTA: check out / beg kuning bawah 32.9–end
s = "cta"; st = 32.9
body = f'''    <div id="{s}-r1" class="c" style="top:420px">{pill(f"{s}-p1", "y", "cart", "Check out sekarang!")}</div>
    <div id="{s}-r2" class="c" style="top:490px">{pill(f"{s}-p2", "y", "bag", "Beg kuning bawah ni")}</div>
    <div id="{s}-arr" class="c" style="top:558px;height:120px">{ILL["arrow"].replace('width="110" height="170"', 'width="78" height="120"')}</div>'''
js = pin(f"#{s}-p1", 0.84) + pin(f"#{s}-p2", 2.0) + f'''    tl.fromTo("#{s}-arr", {{ opacity: 0, y: -30 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }}, 2.14);
    [2.6, 3.0].forEach((t) => {{ tl.to("#{s}-arr", {{ y: 24, duration: 0.15, ease: "power2.in" }}, t); tl.to("#{s}-arr", {{ y: 0, duration: 0.22, ease: "power2.out" }}, t + 0.15); }});
'''
scenes.append(scene(s, st, round(TOTAL - st, 3), body, js)); sfx += [("pop", st + 0.84), ("ding", st + 2.0)]

# fix ripple id clash in the impact scene (ellipses vs pill rows)
f = f"{P}/compositions/impact.html"; t = open(f).read()
for k in ("1", "2", "3"):
    t = t.replace(f'<ellipse id="impact-r{k}"', f'<ellipse id="impact-e{k}"')
t = t.replace('[["#impact-r1x", 2.27], ["#impact-r2", 2.45], ["#impact-r3", 2.63]]', '[["#impact-e1", 2.27], ["#impact-e2", 2.45], ["#impact-e3", 2.63]]')
open(f, "w").write(t)

# SFX: ~24 dB under the original audio (Format C)
LUFS = {"pop": -16.1, "pop-high": -14.4, "impact": -13.5, "cha-ching": -13.6, "ding": -15.2}
DUR = {"pop": .14, "pop-high": .12, "impact": 1.2, "cha-ching": 1.3, "ding": 1.1}
TARGET = SRC_LUFS - 24
out_html = ['''<!doctype html>
<html lang="ms">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #000; }
      #root { position: relative; width: 100%; height: 100%; overflow: hidden; }
      #src { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; z-index: 1; }
      .scene { z-index: 50; }
    </style>
  </head>
  <body>''',
 f'    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920" data-fps="60">',
 '      <!-- Finished video: untouched picture and sound (Format C) -->',
 f'      <video id="src" class="clip" src="assets/footage/source.mp4" data-start="0" data-duration="{TOTAL}" data-media-start="0" data-volume="1" data-track-index="0" data-has-audio="true" playsinline></video>',
 '      <!-- Overlay scenes: hook, pills, illustrations -->']
for sid, st, du in scenes:
    out_html.append(f'      <div id="{sid}" class="scene" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{st}" data-duration="{du}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920"></div>')
out_html.append('      <!-- Sound effects: synthesized, ~24 dB under the original audio -->')
lanes = []
for k, (n, t) in enumerate(sorted(sfx, key=lambda x: x[1])):
    d = min(DUR[n], TOTAL - t); v = round(10 ** ((TARGET - LUFS[n]) / 20), 4)
    for li, e in enumerate(lanes):
        if t >= e: lanes[li] = t + d; lane = 2 + li; break
    else:
        lanes.append(t + d); lane = 2 + len(lanes) - 1
    out_html.append(f'      <audio id="sx{k+1:02d}-{n}" class="clip" src="assets/sfx/{n}.wav" data-start="{round(t,3)}" data-duration="{round(d,3)}" data-volume="{v}" data-track-index="{lane}"></audio>')
out_html += ['    </div>', '    <script>', '      window.__timelines["main"] = gsap.timeline({ paused: true });', '    </script>', '  </body>', '</html>']
open(f"{P}/index.html", "w").write("\n".join(out_html) + "\n")
print("scenes", len(scenes), "sfx", len(sfx))
