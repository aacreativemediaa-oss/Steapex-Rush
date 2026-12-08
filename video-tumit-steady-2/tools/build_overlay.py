# Format C, overlay only: hook + pill groups + infographic cards (no SFX, no illustrations).
# usage: build_fmtc3.py PROJECT SPEC.py
import sys, os
P, SPEC = sys.argv[1], sys.argv[2]
src = open(os.path.join(os.path.dirname(__file__), "build_fmtc.py")).read()
ns = {}
exec(src[src.index("CSS = "):src.index("ILL = {")], ns)   # CSS, ICON, pill
CSS, ICON, pill = ns["CSS"], ns["ICON"], ns["pill"]
ICON["fire"] = '<svg viewBox="0 0 36 36"><circle cx="18" cy="18" r="17" fill="#111"/><path d="M18 7c1 5 7 7 7 13a7 7 0 0 1-14 0c0-3 2-5 3-6 0 2 1 4 3 4-1-4 0-8 1-11z" fill="#ff8a00"/></svg>'
ICON["warn"] = '<svg viewBox="0 0 36 36"><circle cx="18" cy="18" r="17" fill="#111"/><path d="M18 9v11" stroke="#ffd400" stroke-width="4" stroke-linecap="round"/><circle cx="18" cy="26" r="2.4" fill="#ffd400"/></svg>'
CSS += '''
    /* Infographic card (numbers from the Steapex product specification sheet) */
    .ig { position: absolute; display: flex; align-items: center; gap: 22px; background: rgba(17,17,17,.80); border: 4px solid var(--neon);
      border-radius: 24px; padding: 16px 28px 18px 24px; box-shadow: 0 14px 40px rgba(0,0,0,.45); text-align: left; width: max-content; }
    .ig.v { flex-direction: column; align-items: flex-start; gap: 6px; }
    .ig .num { font-family: "Anton"; font-size: 104px; line-height: 1; color: var(--neon); white-space: nowrap; }
    .ig .tx { display: flex; flex-direction: column; gap: 8px; }
    .ig .ttl { font-family: "Anton"; font-size: 44px; line-height: 1.05; color: #fff; text-transform: uppercase; }
    .ig .bar { display: block; width: 100%; height: 14px; border-radius: 7px; background: rgba(255,255,255,.22); overflow: hidden; }
    .ig .fill { display: block; height: 100%; width: 100%; border-radius: 7px; background: var(--neon); transform-origin: 0 50%; }
    .ig .dsc { font-family: "Montserrat"; font-weight: 700; font-size: 28px; line-height: 1.25; color: #f2f2f2; }
    .ig .ico { width: 104px; height: 104px; flex: none; }'''

TRAP = '<svg class="ico" viewBox="0 0 104 104"><path d="M22 74h60l-10-34H32z" fill="#c6ff00" stroke="#000" stroke-width="4" stroke-linejoin="round"/><path d="M52 18v16M44 26l8-9 8 9" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><path d="M12 86h80" stroke="#fff" stroke-width="6" stroke-linecap="round"/></svg>'

exec(open(SPEC).read(), ns)
TOTAL, HOOK, GROUPS = ns["TOTAL"], ns["HOOK"], ns["GROUPS"]

def write_scene(sid, body, script):
    open(f"{P}/compositions/{sid}.html", "w").write(f'''<template>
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
''')

def pin(sel, t):
    return f'    tl.fromTo("{sel}", {{ opacity: 0, scale: 0.5 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }}, {t:.2f});\n'
def out(sels, t):
    return f'    tl.to([{", ".join(chr(34)+s+chr(34) for s in sels)}], {{ opacity: 0, filter: "blur(8px)", duration: 0.15, ease: "power2.in" }}, {t:.2f});\n'

def card(s, k, c, st):
    cid = f"{s}-ig{k}"
    pos = f'top:{c["y"]}px;' + (f'left:{c["x"]}px;' if c.get("x") is not None else 'left:50%;')
    if c.get("w"): pos += f'width:{c["w"]}px;'
    head = TRAP if c.get("icon") == "trap" else f'<span id="{cid}-n" class="num">{c["num"]}</span>'
    bar = f'<span class="bar"><span id="{cid}-f" class="fill"></span></span>' if c.get("pct") else ""
    html = (f'    <div id="{cid}" class="ig{" v" if c.get("vertical") else ""}" style="{pos}">{head}'
            f'<span class="tx"><span class="ttl">{c["ttl"]}</span>{bar}<span class="dsc">{c["dsc"]}</span></span></div>')
    t = c["t"] - st
    cen = c.get("x") is None
    js = (f'    tl.fromTo("#{cid}", {{ opacity: 0, y: 30{", xPercent: -50" if cen else ""} }}, {{ opacity: 1, y: 0{", xPercent: -50" if cen else ""}, duration: 0.4, ease: "power3.out" }}, {t:.2f});\n')
    if c.get("count"):
        n, suf = c["count"]
        js += (f'    (() => {{ const o = {{ v: 0 }}, el = document.querySelector("#{cid}-n");\n'
               f'      tl.fromTo(o, {{ v: 0 }}, {{ v: {n}, duration: 0.9, ease: "power2.out", onUpdate: () => {{ el.textContent = Math.round(o.v) + "{suf}"; }} }}, {t+0.1:.2f}); }})();\n')
    if c.get("pct"):
        js += f'    tl.fromTo("#{cid}-f", {{ scaleX: 0 }}, {{ scaleX: {c["pct"]/100:.2f}, duration: 0.9, ease: "power2.out" }}, {t+0.1:.2f});\n'
    return cid, html, js

scenes = []
h = HOOK; s = "hook"
pills_h = ""
js_extra = ""
for i, (cls, icon, text, t) in enumerate(h.get("pills", [])):
    pills_h += f'\n    <div id="{s}-r{i+1}" class="c" style="top:{h["y"]+380+70*i}px">{pill(f"{s}-p{i+1}", cls, icon, text)}</div>'
    js_extra += pin(f"#{s}-p{i+1}", t)
body = f'''    <div id="{s}-chipw" class="c" style="top:{h["y"]}px"><span id="{s}-chip" class="chip">{h["chip"]}</span></div>
    <div id="{s}-hl" class="c" style="top:{h["y"]+72}px"><span class="hl1">{h["l1"]}</span><span class="hl2">{h["l2"]}</span></div>
    <div id="{s}-subw" class="c" style="top:{h["y"]+270}px"><span id="{s}-sub" class="subb"><span>{h["sub"]}</span></span></div>''' + pills_h
js = f'''    tl.fromTo("#{s}-hl", {{ scale: 1.12 }}, {{ scale: 1, duration: 0.4, ease: "expo.out" }}, 0);
    [[16, -8], [-12, 7], [9, 9], [-6, -5], [4, 3], [-2, -1], [0, 0]].forEach(([x, y], i) => tl.to("#{s}-hl", {{ x, y, duration: 0.05, ease: "none" }}, 0.03 + i * 0.05));
    tl.fromTo("#{s}-chip", {{ opacity: 0, y: -14 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power4.out" }}, {h["chip_t"]:.2f});
    tl.fromTo("#{s}-sub", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(1.8)" }}, {h["sub_t"]:.2f});
''' + js_extra + out([f"#{s}-chipw", f"#{s}-hl", f"#{s}-subw"] + [f"#{s}-r{i+1}" for i in range(len(h.get("pills", [])))], h["end"] - 0.18)
write_scene(s, body, js); scenes.append((s, 0, h["end"]))

for g in GROUPS:
    s, st, en, y = g["id"], g["start"], g["end"], g["y"]
    rows, js, ids = [], "", []
    for i, (cls, icon, text, t) in enumerate(g.get("pills", [])):
        rid = f"{s}-r{i+1}"
        rows.append(f'    <div id="{rid}" class="c" style="top:{y + 70*i}px">{pill(f"{s}-p{i+1}", cls, icon, text)}</div>')
        js += pin(f"#{s}-p{i+1}", t - st); ids.append(f"#{rid}")
    for k, c in enumerate(g.get("cards", []), 1):
        cid, html, cj = card(s, k, c, st)
        rows.append(html); js += cj; ids.append(f"#{cid}")
    if not g.get("hold"):
        js += out(ids, en - st - 0.18)
    write_scene(s, "\n".join(rows), js); scenes.append((s, st, round(en - st, 3)))

o = ['''<!doctype html>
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
 '      <!-- Overlay scenes: hook, pills, infographics (no sound effects for this video) -->']
for sid, st, du in scenes:
    o.append(f'      <div id="{sid}" class="scene" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{st}" data-duration="{du}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920"></div>')
o += ['    </div>', '    <script>', '      window.__timelines["main"] = gsap.timeline({ paused: true });', '    </script>', '  </body>', '</html>']
open(f"{P}/index.html", "w").write("\n".join(o) + "\n")
print("scenes", len(scenes))
