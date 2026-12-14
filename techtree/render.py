"""Render techtree.yaml as an SVG in the Supersymmetry progression-tree style. Usage: python3 render.py"""
from collections import defaultdict
from pathlib import Path
from xml.sax.saxutils import escape
import sys
import yaml

HERE = Path(__file__).parent
CW, NW, NH, RH = 204, 168, 44, 78          # column width, node size, row height
X0, Y0, PANEL = 36, 260, 640               # left margin, first band top, right panel width
W = X0 + 6 * CW + 36 + PANEL
GUTTERS = [X0 + k * CW for k in range(7)]  # 7 vertical gutters (left of col 0 .. right of col 5)


def validate(data):
    seen_ids = set()
    for age in data["ages"]:
        coords = set()
        for n in age["nodes"]:
            nid, col, row = n["id"], n["col"], n["row"]
            if nid in seen_ids:
                raise ValueError(f"Duplicate node id: {nid}")
            if not (0 <= col <= 5):
                raise ValueError(f"Node {nid} has col={col} outside 0..5")
            if (col, row) in coords:
                raise ValueError(f"Collision in age {age['id']} at (col={col}, row={row}) for node {nid}")
            seen_ids.add(nid)
            coords.add((col, row))
    for age in data["ages"]:
        for n in age["nodes"]:
            for d in n.get("deps", []):
                if d not in seen_ids:
                    raise ValueError(f"Missing dep id '{d}' referenced by '{n['id']}'")


def rounded_path(pts, r=6):
    clean = [pts[0]]
    for p in pts[1:]:
        if p != clean[-1]:
            clean.append(p)
    if len(clean) < 2:
        return ""
    # Collapse collinear intermediate points
    simp = [clean[0]]
    for i in range(1, len(clean) - 1):
        x0, y0 = simp[-1]
        x1, y1 = clean[i]
        x2, y2 = clean[i + 1]
        if (x0 == x1 == x2) or (y0 == y1 == y2):
            continue
        simp.append((x1, y1))
    simp.append(clean[-1])

    d = [f"M{simp[0][0]:.1f},{simp[0][1]:.1f}"]
    for i in range(1, len(simp) - 1):
        px, py = simp[i - 1]
        cx, cy = simp[i]
        nx, ny = simp[i + 1]
        dx1, dy1 = cx - px, cy - py
        dx2, dy2 = nx - cx, ny - cy
        l1 = abs(dx1) + abs(dy1)
        l2 = abs(dx2) + abs(dy2)
        rad = min(r, l1 / 2, l2 / 2)
        if rad < 0.5:
            d.append(f"L{cx:.1f},{cy:.1f}")
            continue
        ax = cx - (rad if dx1 > 0 else (-rad if dx1 < 0 else 0))
        ay = cy - (rad if dy1 > 0 else (-rad if dy1 < 0 else 0))
        bx = cx + (rad if dx2 > 0 else (-rad if dx2 < 0 else 0))
        by = cy + (rad if dy2 > 0 else (-rad if dy2 < 0 else 0))
        d.append(f"L{ax:.1f},{ay:.1f} Q{cx:.1f},{cy:.1f} {bx:.1f},{by:.1f}")
    d.append(f"L{simp[-1][0]:.1f},{simp[-1][1]:.1f}")
    return " ".join(d)


def vseg_blocked(x, y1, y2, boxes):
    lo, hi = min(y1, y2), max(y1, y2)
    for bx, by in boxes:
        if bx - 3 <= x <= bx + NW + 3 and not (hi <= by - 3 or lo >= by + NH + 3):
            return True
    return False


def main():
    data = yaml.safe_load((HERE / "techtree.yaml").read_text())
    validate(data)

    pos, bands, y = {}, [], Y0
    for age in data["ages"]:
        rows = max(n["row"] for n in age["nodes"]) + 1
        h = rows * RH + 32
        for n in age["nodes"]:
            x = X0 + n["col"] * CW + (CW - NW) / 2
            ny = y + 26 + n["row"] * RH
            pos[n["id"]] = (x, ny, age["color"], age["id"], n)
        bands.append((age, y, h))
        y += h + 16

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{y + 40}" font-family="Arial, sans-serif">',
        '<rect width="100%" height="100%" fill="#fff"/>',
        '<defs>',
    ]
    for age in data["ages"]:
        c = age["color"]
        out.append(
            f'<marker id="arr-{age["id"]}" markerUnits="userSpaceOnUse" markerWidth="9" markerHeight="9" '
            f'refX="8" refY="4.5" orient="auto">'
            f'<path d="M0,1 L8,4.5 L0,8 Z" fill="{c}"/></marker>'
        )
    out.extend([
        '</defs>',
        '<text x="70" y="100" font-size="30" fill="#1b2a8a" font-weight="bold">THE</text>',
        '<text x="64" y="175" font-size="84" font-weight="900" fill="#0d1c24">TYPE OMEGA</text>',
        '<text x="70" y="220" font-size="28" fill="#1b2a8a" font-weight="bold">PROGRESSION TREE</text>',
        '<text x="70" y="246" font-size="15" fill="#777">Draft · direction, not commitment · Current scope: Steam → HV</text>',
    ])

    for age, by, h in bands:
        c = age["color"]
        out.append(f'<rect x="{X0-20}" y="{by}" width="{6*CW+40}" height="{h}" fill="none" stroke="{c}" stroke-width="3"/>')
        px = X0 + 6 * CW + 50
        out.append(f'<text x="{px}" y="{by+38}" font-size="34" font-weight="bold" fill="{c}">{escape(age["title"])}</text>')
        out.append(f'<text x="{px}" y="{by+64}" font-size="17" font-weight="bold" fill="{c}">{escape(age["tag"].upper())}</text>')
        for i, g in enumerate(age["goals"]):
            out.append(f'<text x="{px}" y="{by+100+i*28}" font-size="16" fill="{c}">· {escape(g.upper())}</text>')

    boxes = [(x, ny) for x, ny, _, _, _ in pos.values()]
    age_index = {a["id"]: i for i, a in enumerate(data["ages"])}
    age_short = {a["id"]: a["title"].split(" ·")[0].replace(" AGE", "") for a in data["ages"]}
    far_tags = defaultdict(list)
    gutter_use = defaultdict(int)

    for nid, (x, ny, _, dst_age, n) in pos.items():
        tx, ty = x + NW / 2, ny - 4
        y_merge = ny - 13
        for d in n.get("deps", []):
            px_, py_, src_c, src_age, src_n = pos[d]
            # A dependency more than one age back becomes a small "from" tag on the box instead of a long line
            # that would cross every age in between.
            if age_index[dst_age] - age_index[src_age] > 1:
                far_tags[nid].append((src_c, f"from {src_n['label']} ({age_short[src_age]})"))
                continue
            sx, sy = px_ + NW / 2, py_ + NH
            y_trunk = sy + 12
            cross = src_age != dst_age
            dash = ' stroke-dasharray="6,4"' if cross else ''

            if abs(sx - tx) < 0.5 and sy < ty and not vseg_blocked(sx, sy, ty, boxes):
                pts = [(sx, sy), (tx, ty)]
            elif y_trunk <= y_merge and (y_merge - y_trunk) < 28:
                y_mid = (y_trunk + y_merge) / 2
                pts = [(sx, sy), (sx, y_mid), (tx, y_mid), (tx, ty)]
            elif sy < ty and not vseg_blocked(tx, y_trunk, y_merge, boxes):
                pts = [(sx, sy), (sx, y_trunk), (tx, y_trunk), (tx, y_merge), (tx, ty)]
            elif sy < ty and not vseg_blocked(sx, y_trunk, y_merge, boxes):
                pts = [(sx, sy), (sx, y_merge), (tx, y_merge), (tx, ty)]
            else:
                mid_x = (sx + tx) / 2
                g_idx = min(range(len(GUTTERS)), key=lambda i: abs(GUTTERS[i] - mid_x))
                lane = gutter_use[g_idx]
                gutter_use[g_idx] += 1
                offset = ((lane % 5) - 2) * 4.0
                gx = GUTTERS[g_idx] + offset
                pts = [(sx, sy), (sx, y_trunk), (gx, y_trunk), (gx, y_merge), (tx, y_merge), (tx, ty)]

            path_d = rounded_path(pts, r=6)
            out.append(
                f'<path d="{path_d}" fill="none" stroke="{src_c}" stroke-width="2" '
                f'stroke-linecap="round"{dash} marker-end="url(#arr-{src_age})"/>'
            )

    for nid, (x, ny, c, _, n) in pos.items():
        spine = n["col"] == 2
        out.append(f'<rect x="{x}" y="{ny}" width="{NW}" height="{NH}" rx="6" fill="#fff" stroke="{c}" stroke-width="{4 if spine else 2.2}"/>')
        words, lines, cur = n["label"].split(), [], ""
        for w in words:
            if len(cur) + len(w) > 21 and cur:
                lines.append(cur)
                cur = w
            else:
                cur = f"{cur} {w}".strip()
        lines.append(cur)
        for i, ln in enumerate(lines):
            ty = ny + NH / 2 + 5 + (i - (len(lines) - 1) / 2) * 15
            out.append(f'<text x="{x+NW/2}" y="{ty}" font-size="13.5" text-anchor="middle" fill="#111">{escape(ln)}</text>')

    for nid, tags in far_tags.items():
        x, ny, _, _, _ = pos[nid]
        for i, (c, text) in enumerate(tags):
            out.append(f'<text x="{x+NW/2}" y="{ny+NH+11+i*11}" font-size="9.5" font-style="italic" '
                       f'text-anchor="middle" fill="{c}">{escape(text)}</text>')

    out.append("</svg>")
    (HERE / "techtree.svg").write_text("\n".join(out))


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"Validation error: {e}", file=sys.stderr)
        sys.exit(1)
