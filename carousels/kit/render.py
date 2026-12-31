"""Daily Money Motivation carousel renderer. Usage: python3 render.py ../content/YYYY-MM-DD.json ...
Writes ../slides/<date>_<slot>_<key>/01.jpg ... and prints any layout warnings."""
import html as H, io, json, re, sys
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

KIT = Path(__file__).resolve().parent
OUT = KIT.parent / "slides"
PHOTOS = {
 "office": dict(src="img/office.jpg", w=768, h=1376, cx=385, top=435, head=175, filt="brightness(.88) contrast(1.04)"),
 "sofa": dict(src="img/sofa.jpg", w=714, h=1280, cx=365, top=205, head=265, filt="brightness(.68) saturate(.85) sepia(.22) contrast(1.06)"),
}
CSS = (KIT / "style.css").read_text()
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="#E3B13C" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
SIDES = ["right", "left", "right", "left", "center"]

def photo(name, face_x, head_px, hair_y):
    p = PHOTOS[name]; s = head_px / p["head"]
    W, Hh = p["w"]*s, p["h"]*s; left = face_x - p["cx"]*s; top = hair_y - p["top"]*s
    m = []
    if left > 0: m.append("linear-gradient(to right, transparent 0%, #000 34%)")
    if left + W < 1080: m.append("linear-gradient(to left, transparent 0%, #000 34%)")
    m.append("linear-gradient(to top, transparent 0%, #000 22%)"); mask = ", ".join(m)
    return (f'<img class="photo" src="{p["src"]}" style="width:{W:.0f}px;height:{Hh:.0f}px;left:{left:.0f}px;top:{top:.0f}px;'
            f'filter:{p["filt"]};-webkit-mask-image:{mask};mask-image:{mask};-webkit-mask-composite:source-in;mask-composite:intersect;">')

def gold(t, tag="em"): return re.sub(r"\*(.+?)\*", rf"<{tag}>\1</{tag}>", H.escape(t, quote=False))
def wordmark(pos): return f'<div class="wm {pos}"><span class="wm-a">DAILY</span><span class="wm-b"><span>MONEY MOTIVATION</span></span></div>'
def page(body): return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body><div class='slide'>{body}</div></body></html>"

def cover(n, post):
    img = photo("office", 540, 298, 130) if n % 2 else photo("sofa", 540, 413, 110)
    lines = "<br>".join(gold(l) for l in post["c"])
    return page(f"""{img}<div class="cover-shade"></div><div class="frame"></div>{wordmark('left')}
      <div class="cover-col"><div class="headline" id="hl">{lines}</div><div class="cover-bar"></div>
      <div class="cover-sub">{gold(post['sub'], 'b')}</div></div><div class="swipe">Swipe <i>{ARROW}</i></div>""")

def point(n, post, i, pt):
    t, w, b1, b2 = pt[:4]; note = pt[4] if len(pt) > 4 else ""
    tone = "dark" if (i + n) % 2 else "gold"; ph = ["office", "sofa"][(n + i) % 2]
    side = SIDES[i % len(SIDES)]
    if n % 2 == 0 and side != "center": side = "left" if side == "right" else "right"
    fx = {"right": 770, "left": 310, "center": 540}[side]; wm = "right" if side == "left" else "left"
    note_html = f'<div class="note">{H.escape(note)}</div>' if note else ""
    return page(f"""{photo(ph, fx, 268, 92)}<div class="shade"></div><div class="frame"></div>{wordmark(wm)}
      <div class="card {tone}" id="card"><div class="badge">{i+1}</div><div class="title">{H.escape(t)}</div>
      <div class="why">{H.escape(w)}</div><span class="label">{H.escape(post['lab'])}</span>
      <ul><li>{H.escape(b1)}</li><li>{H.escape(b2)}</li></ul>{note_html}</div>""")

def cta(n, post):
    ph = "sofa" if n % 2 else "office"; tone = "gold" if n % 2 else "dark"
    disc = ""
    if post.get("fin"):
        disc = "Educational content only. Not financial advice." + (" Capital at risk." if post.get("risk") else "")
        disc = f'<div class="note">{disc}</div>'
    return page(f"""{photo(ph, 540, 268, 92)}<div class="shade"></div><div class="frame"></div>
      <div class="card {tone}" id="card" style="padding-top:66px"><div class="redbar"></div><div class="title">{H.escape(post['cta'])}</div>
      <span class="label">Before you go…</span><ul><li>Save this for later</li><li>Send it to someone who needs it</li><li>Follow for daily money motivation</li></ul>{disc}</div>
      {wordmark('bottom')}""")

# Shrinks headline/card text until it fits. maxh is the tallest a card may be.
FIT = """(maxh) => { const hl = document.getElementById('hl');
  if (hl) { let f = 188; hl.style.fontSize = f+'px'; while ((hl.scrollWidth > 912 || hl.offsetHeight > 540) && f > 80) { f -= 4; hl.style.fontSize = f+'px'; } return f >= 96 ? null : 'headline too long'; }
  const c = document.getElementById('card'), T = c.querySelector('.title'), W = c.querySelector('.why'), L = c.querySelectorAll('li'),
    N = c.querySelector('.note'), lab = c.querySelector('.label');
  let tf = 108, wf = 33, lf = 37, k = 0;
  while (c.offsetHeight > maxh && k < 40) { k++; if (tf > 80) tf -= 4; if (W && wf > 27) wf -= 1; if (lf > 30) lf -= 1;
    T.style.fontSize = tf+'px'; if (W) W.style.fontSize = wf+'px'; L.forEach(l => l.style.fontSize = lf+'px');
    if (k > 6) { lab.style.margin = '28px auto 18px'; if (N) N.style.marginTop = '20px'; c.style.paddingBottom = '50px'; } }
  return c.offsetHeight > maxh ? 'card overflows' : null; }"""

def main(files):
    warn, count = [], 0
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1350})
        for f in files:
            day = json.loads(Path(f).read_text(encoding="utf-8"))
            for n, post in enumerate(day["posts"], 1):
                slot = post.get("slot", n)
                d = OUT / f"{day['date']}_{slot}_{post['key']}"; d.mkdir(parents=True, exist_ok=True)
                slides = [(cover(slot, post), 0)]
                slides += [(point(slot, post, i, pt), 884) for i, pt in enumerate(post["pts"])]
                slides.append((cta(slot, post), 820))   # 820 keeps the card clear of the bottom logo
                for k, (htm, maxh) in enumerate(slides, 1):
                    tmp = KIT / "_slide.html"; tmp.write_text(htm, encoding="utf-8")
                    pg.goto(tmp.as_uri()); pg.wait_for_load_state("load"); pg.evaluate("document.fonts.ready")
                    r = pg.evaluate(FIT, maxh)
                    if r: warn.append(f"{d.name}/{k:02d}: {r}")
                    png = pg.screenshot(clip={"x": 0, "y": 0, "width": 1080, "height": 1350})
                    Image.open(io.BytesIO(png)).convert("RGB").save(d / f"{k:02d}.jpg", "JPEG", quality=90, optimize=True)
                    count += 1
                print(d.name, len(slides), "slides")
        b.close()
    (KIT / "_slide.html").unlink(missing_ok=True)
    print("total", count, "warnings", warn or "none")

if __name__ == "__main__":
    main(sys.argv[1:])
