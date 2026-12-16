"""Rasmli savollar uchun umumiy yordamchilar: SVG chizish, turtle (LOGO) va tekshiruvlar.
Barcha rasmlar kod bilan chiziladi; javoblar simulyatsiya orqali hisoblanadi."""
import math, random

INK = '#1b2a4a'
ACC = '#d9480f'
FILL = '#4dabf7'


def num(x):
    x = round(x, 1)
    return str(int(x)) if x == int(x) else str(x)


def svg(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {num(w)} {num(h)}" width="{num(w)}" height="{num(h)}" font-family="Arial,sans-serif">{body}</svg>'


# ---------------- LOGO ----------------
def parse_logo(src):
    toks = src.replace('[', ' [ ').replace(']', ' ] ').split()
    pos = 0

    def block():
        nonlocal pos
        out = []
        while pos < len(toks) and toks[pos] != ']':
            t = toks[pos].upper(); pos += 1
            if t == 'REPEAT':
                n = int(toks[pos]); pos += 1
                assert toks[pos] == '['; pos += 1
                body = block()
                assert toks[pos] == ']'; pos += 1
                out.append(('REPEAT', n, body))
            elif t in ('FD', 'BK', 'RT', 'LT'):
                out.append((t, float(toks[pos]))); pos += 1
            elif t in ('PU', 'PD'):
                out.append((t,))
            else:
                raise ValueError(t)
        return out
    prog = block()
    assert pos == len(toks)
    return prog


def run_logo(src):
    """Toshbaqa (0,0) da, yuqoriga qarab, pero pastda. Qaytaradi: kesmalar, oxirgi holat, jami yo'l."""
    x = y = 0.0; h = 90.0; pen = True; segs = []; dist = 0.0; turns = 0.0

    def ex(prog):
        nonlocal x, y, h, pen, dist, turns
        for c in prog:
            if c[0] == 'REPEAT':
                for _ in range(c[1]):
                    ex(c[2])
            elif c[0] in ('FD', 'BK'):
                d = c[1] if c[0] == 'FD' else -c[1]
                nx = x + d * math.cos(math.radians(h)); ny = y + d * math.sin(math.radians(h))
                if pen:
                    segs.append((x, y, nx, ny))
                x, y = nx, ny; dist += abs(c[1])
            elif c[0] == 'RT':
                h -= c[1]; turns += c[1]
            elif c[0] == 'LT':
                h += c[1]; turns -= c[1]
            elif c[0] == 'PU':
                pen = False
            elif c[0] == 'PD':
                pen = True
    ex(parse_logo(src))
    return segs, (x, y, h % 360), dist, turns


def shape_key(segs, prec=0.05):
    """O'lcham va joylashuvga bog'liq bo'lmagan shakl kaliti (ko'rinishi bir xil shakllarni aniqlash uchun)."""
    pts = [p for s in segs for p in ((s[0], s[1]), (s[2], s[3]))]
    mx = min(p[0] for p in pts); my = min(p[1] for p in pts)
    sc = max(max(p[0] for p in pts) - mx, max(p[1] for p in pts) - my) or 1
    def r(v): return round(v / prec)
    # kesmalarni kichik bo'laklarga bo'lib nuqtalar to'plami sifatida solishtiramiz
    S = set()
    for a, b, c, d in segs:
        n = max(1, int(math.hypot(c - a, d - b) / sc / prec * 2))
        for i in range(n + 1):
            t = i / n
            S.add((r(((a + (c - a) * t) - mx) / sc), r(((b + (d - b) * t) - my) / sc)))
    return frozenset(S)


def same_shape(k1, k2):
    if not k1 or not k2:
        return False
    inter = len(k1 & k2)
    return inter / max(len(k1), len(k2)) > 0.6


def logo_svg(segs, size=150, pad=10, start=True):
    pts = [p for s in segs for p in ((s[0], s[1]), (s[2], s[3]))] + [(0, 0)]
    mx = min(p[0] for p in pts); Mx = max(p[0] for p in pts)
    my = min(p[1] for p in pts); My = max(p[1] for p in pts)
    sc = (size - 2 * pad) / max(Mx - mx, My - my, 1e-9)
    W = (Mx - mx) * sc + 2 * pad; H = (My - my) * sc + 2 * pad
    W = max(W, 40); H = max(H, 40)
    ox = (W - (Mx - mx) * sc) / 2; oy = (H - (My - my) * sc) / 2
    def X(v): return num(ox + (v - mx) * sc)
    def Y(v): return num(H - (oy + (v - my) * sc))
    d = ''.join(f'M{X(a)} {Y(b)}L{X(c)} {Y(e)}' for a, b, c, e in segs)
    body = f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
    if start:
        body += f'<circle cx="{X(0)}" cy="{Y(0)}" r="3.5" fill="{ACC}"/>'
    return svg(W, H, body)


def opts4(rng, right, wrong, key=lambda v: v):
    """right + 3 ta noto'g'ri (takrorlanmas) -> (o, a)."""
    seen = {key(right)}; ws = []
    for w in wrong:
        k = key(w)
        if k in seen:
            continue
        seen.add(k); ws.append(w)
        if len(ws) == 3:
            break
    assert len(ws) == 3, (right, wrong)
    o = [right] + ws; rng.shuffle(o)
    return o, o.index(right)
