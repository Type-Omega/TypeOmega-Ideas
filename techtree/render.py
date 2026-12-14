"""Render techtree.yaml as an SVG in the Supersymmetry progression-tree style. Usage: python3 render.py"""
from pathlib import Path
from xml.sax.saxutils import escape
import yaml

HERE = Path(__file__).parent
CW, NW, NH, RH = 190, 168, 44, 66          # column width, node size, row height
X0, Y0, PANEL = 30, 260, 640               # left margin, first band top, right panel width
W = X0 + 6 * CW + 30 + PANEL

def main():
    data = yaml.safe_load((HERE / "techtree.yaml").read_text())
    pos, bands, y = {}, [], Y0
    for age in data["ages"]:
        rows = max(n["row"] for n in age["nodes"]) + 1
        h = rows * RH + 40
        for n in age["nodes"]:
            pos[n["id"]] = (X0 + n["col"] * CW + (CW - NW) / 2 + 10, y + 26 + n["row"] * RH, age["color"], n)
        bands.append((age, y, h))
        y += h + 14
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{y + 40}" font-family="Arial, sans-serif">',
           f'<rect width="100%" height="100%" fill="#fff"/>',
           '<text x="70" y="100" font-size="30" fill="#1b2a8a" font-weight="bold">THE</text>',
           '<text x="64" y="175" font-size="84" font-weight="900" fill="#0d1c24">TYPE OMEGA</text>',
           '<text x="70" y="220" font-size="28" fill="#1b2a8a" font-weight="bold">PROGRESSION TREE</text>',
           '<text x="70" y="246" font-size="15" fill="#777">Draft · ideas, not decisions · it will change as the pack scales</text>']
    for age, by, h in bands:
        c = age["color"]
        out.append(f'<rect x="{X0-20}" y="{by}" width="{6*CW+40}" height="{h}" fill="none" stroke="{c}" stroke-width="3"/>')
        px = X0 + 6 * CW + 50
        out.append(f'<text x="{px}" y="{by+38}" font-size="34" font-weight="bold" fill="{c}">{escape(age["title"])}</text>')
        out.append(f'<text x="{px}" y="{by+64}" font-size="17" font-weight="bold" fill="{c}">{escape(age["tag"].upper())}</text>')
        for i, g in enumerate(age["goals"]):
            out.append(f'<text x="{px}" y="{by+100+i*28}" font-size="16" fill="{c}">·{escape(g.upper())}</text>')
    for nid, (x, ny, c, n) in pos.items():
        for d in n.get("deps", []):
            px_, py_, _, _ = pos[d]
            sx, sy, tx, ty = px_ + NW / 2, py_ + NH, x + NW / 2, ny
            mid = ty - 11
            out.append(f'<path d="M{sx},{sy} V{mid} H{tx} V{ty}" fill="none" stroke="#8a8a8a" stroke-width="1.2"/>')
            out.append(f'<path d="M{tx-4},{ty-6} L{tx},{ty} L{tx+4},{ty-6}" fill="none" stroke="#8a8a8a" stroke-width="1.2"/>')
    for nid, (x, ny, c, n) in pos.items():
        spine = n["col"] == 2
        out.append(f'<rect x="{x}" y="{ny}" width="{NW}" height="{NH}" rx="6" fill="#fff" stroke="{c}" stroke-width="{4 if spine else 2.2}"/>')
        words, lines, cur = n["label"].split(), [], ""
        for w in words:
            if len(cur) + len(w) > 21 and cur:
                lines.append(cur); cur = w
            else:
                cur = f"{cur} {w}".strip()
        lines.append(cur)
        for i, ln in enumerate(lines):
            ty = ny + NH / 2 + 5 + (i - (len(lines) - 1) / 2) * 15
            out.append(f'<text x="{x+NW/2}" y="{ty}" font-size="13.5" text-anchor="middle" fill="#111">{escape(ln)}</text>')
    out.append("</svg>")
    (HERE / "techtree.svg").write_text("\n".join(out))

if __name__ == "__main__":
    main()
