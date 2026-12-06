"""Generate README visuals and the plugin icon. Run: python -I scripts/make_assets.py

Pure standard library: SVGs are written as text, the PNG icon is rasterized
with 2x supersampling and saved with zlib.
"""
import math
import pathlib
import struct
import zlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace"

THEMES = {
    "light": dict(bg="#F7F6F2", card="#FFFFFF", ink="#1F2328", muted="#59636E", line="#D8DEE4",
                  a="#0F7B6C", b="#6E56CF", a_soft="#DDF3EE", b_soft="#ECE8FB"),
    "dark": dict(bg="#0D1117", card="#161B22", ink="#E6EDF3", muted="#9198A1", line="#30363D",
                 a="#3FB9A3", b="#A493F0", a_soft="#12302B", b_soft="#251F3D"),
}


def mark(t, x, y, s):
    """Logo mark: two interlocking chevrons (you + Claude) with a shared cursor."""
    k = s / 100
    return f"""
  <g transform="translate({x},{y}) scale({k})">
    <rect x="0" y="0" width="100" height="100" rx="24" fill="{t['card']}" stroke="{t['line']}" stroke-width="2"/>
    <path d="M44 28 L22 50 L44 72" fill="none" stroke="{t['a']}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="M56 28 L78 50 L56 72" fill="none" stroke="{t['b']}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
    <rect x="46" y="44" width="8" height="12" rx="2" fill="{t['ink']}"/>
  </g>"""


def banner(name):
    t = THEMES[name]
    pills = [("Teach mode", t["a"], t["a_soft"]), ("Direct mode", t["b"], t["b_soft"]),
             ("README + LEARN.md", t["a"], t["a_soft"]), ("Any language", t["b"], t["b_soft"])]
    px, pill_svg = 300, []
    for label, fg, bg in pills:
        w = 22 + len(label) * 8.6
        pill_svg.append(f'<rect x="{px}" y="232" width="{w:.0f}" height="34" rx="17" fill="{bg}"/>'
                        f'<text x="{px + w / 2:.0f}" y="254" text-anchor="middle" font-family="{FONT}" '
                        f'font-size="15" font-weight="600" fill="{fg}">{label}</text>')
        px += w + 12
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="320" viewBox="0 0 1200 320" role="img" aria-labelledby="t d">
  <title id="t">pair-build</title>
  <desc id="d">Build it with Claude, not just by Claude.</desc>
  <rect width="1200" height="320" rx="20" fill="{t['bg']}"/>
  <g opacity="0.55" fill="none" stroke="{t['line']}" stroke-width="1">
    {''.join(f'<path d="M{x} 0 V320"/>' for x in range(940, 1200, 40))}
    {''.join(f'<path d="M940 {y} H1200"/>' for y in range(0, 320, 40))}
  </g>
  {mark(t, 80, 80, 160)}
  <text x="300" y="132" font-family="{FONT}" font-size="64" font-weight="700" fill="{t['ink']}" letter-spacing="-1.5">pair-build</text>
  <text x="302" y="184" font-family="{FONT}" font-size="26" fill="{t['muted']}">Build it <tspan fill="{t['a']}" font-weight="600">with</tspan> Claude, not just <tspan fill="{t['b']}" font-weight="600">by</tspan> Claude.</text>
  {''.join(pill_svg)}
  <g font-family="{MONO}" font-size="15" fill="{t['muted']}">
    <text x="972" y="118">// chunk 3 of 9</text>
    <text x="972" y="150"><tspan fill="{t['a']}">you</tspan>: name it greeting</text>
    <text x="972" y="182"><tspan fill="{t['b']}">claude</tspan>: line 1 does…</text>
    <text x="972" y="214">✓ you wrote 4/10</text>
  </g>
</svg>
"""


def demo(name):
    t = THEMES[name]
    lines = [
        ("you", "build me a tip calculator"),
        ("claude", "Let's build it together. Two quick questions first:"),
        ("", "1. Want an extra LEARN.md that explains the project simply?"),
        ("", "2. Should I explain why and how each line is written as we go?"),
        ("you", "yes and yes — I've never coded before"),
        ("claude", "Chunk 1 of 6 · style a (I write, I explain every line)"),
        ("code", '<input id="bill" type="number" placeholder="Bill">'),
        ("code", '<input id="tip" type="number" placeholder="Tip %">'),
        ("claude", "`id` gives the box a name so our code can find it later."),
        ("", "Quick check: why do you think both boxes need different ids?"),
        ("you", "so we can tell them apart?"),
        ("claude", "Exactly. Chunk 2 · style b — before I write it: what should"),
        ("", "the button say? You decide."),
    ]
    y, rows = 92, []
    for who, text in lines:
        text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        if who == "code":
            rows.append(f'<rect x="96" y="{y - 19}" width="760" height="28" rx="6" fill="{t["bg"]}"/>'
                        f'<text x="110" y="{y}" fill="{t["ink"]}">{text}</text>')
        else:
            if who:
                color = t["a"] if who == "you" else t["b"]
                rows.append(f'<text x="40" y="{y}" fill="{color}" font-weight="700">{who}</text>')
            rows.append(f'<text x="110" y="{y}" fill="{t["ink"] if who != "claude" else t["ink"]}">{text}</text>')
        y += 34 if who != "code" else 32
    h = y + 24
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{h}" viewBox="0 0 900 {h}" role="img" aria-labelledby="t d">
  <title id="t">Example pair-build conversation</title>
  <desc id="d">An example of Teach mode: two opening questions, a first chunk explained line by line, then a decision handed to the user.</desc>
  <rect width="900" height="{h}" rx="14" fill="{t['card']}" stroke="{t['line']}"/>
  <path d="M0 14 A14 14 0 0 1 14 0 H886 A14 14 0 0 1 900 14 V44 H0 Z" fill="{t['bg']}"/>
  <circle cx="26" cy="22" r="6" fill="#FF5F57"/><circle cx="46" cy="22" r="6" fill="#FEBC2E"/><circle cx="66" cy="22" r="6" fill="#28C840"/>
  <text x="450" y="27" text-anchor="middle" font-family="{FONT}" font-size="13" fill="{t['muted']}">example conversation · Teach mode</text>
  <g font-family="{MONO}" font-size="15">
    {''.join(rows)}
  </g>
</svg>
"""


def write_png(path, size, pixels):
    raw = b"".join(b"\x00" + bytes(row) for row in pixels)
    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    png = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))
    path.write_bytes(png)


def seg_dist(px, py, ax, ay, bx, by):
    dx, dy = bx - ax, by - ay
    u = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
    return math.hypot(px - (ax + u * dx), py - (ay + u * dy))


def icon(size=512, ss=2):
    """Square app icon: dark tile, teal + violet chevrons, white cursor."""
    n = size * ss
    def hexrgb(h):
        return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
    bg, a, b, cur = hexrgb("#161B22"), hexrgb("#3FB9A3"), hexrgb("#A493F0"), hexrgb("#F0F6FC")
    stroke = 0.09 * n / 2
    left = [(0.44, 0.28), (0.22, 0.50), (0.44, 0.72)]
    right = [(0.56, 0.28), (0.78, 0.50), (0.56, 0.72)]
    radius = 0.22 * n
    acc = [[[0, 0, 0, 0] for _ in range(size)] for _ in range(size)]
    for Y in range(n):
        y = (Y + 0.5) / n
        row = acc[Y // ss]
        for X in range(n):
            x = (X + 0.5) / n
            # rounded-square mask
            cx = min(max(X + 0.5, radius), n - radius)
            cy = min(max(Y + 0.5, radius), n - radius)
            if math.hypot(X + 0.5 - cx, Y + 0.5 - cy) > radius:
                continue
            col = bg
            if min(seg_dist(x, y, *left[0], *left[1]), seg_dist(x, y, *left[1], *left[2])) * n < stroke:
                col = a
            elif min(seg_dist(x, y, *right[0], *right[1]), seg_dist(x, y, *right[1], *right[2])) * n < stroke:
                col = b
            elif 0.46 <= x <= 0.54 and 0.44 <= y <= 0.56:
                col = cur
            p = row[X // ss]
            p[0] += col[0]; p[1] += col[1]; p[2] += col[2]; p[3] += 255
    k = ss * ss
    pixels = []
    for row in acc:
        out = []
        for r, g, bb, al in row:
            if al:
                cov = al / 255
                out += [round(r / cov), round(g / cov), round(bb / cov), round(al / k)]
            else:
                out += [0, 0, 0, 0]
        pixels.append(out)
    return pixels


if __name__ == "__main__":
    ASSETS.mkdir(exist_ok=True)
    for theme in THEMES:
        (ASSETS / f"banner-{theme}.svg").write_text(banner(theme), encoding="utf-8")
        (ASSETS / f"demo-{theme}.svg").write_text(demo(theme), encoding="utf-8")
    write_png(ROOT / ".claude-plugin" / "icon.png", 512, icon())
    print("wrote", sorted(p.name for p in ASSETS.iterdir()), "+ .claude-plugin/icon.png")
