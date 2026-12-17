"""Tuzilmali algoritmdan (ketma-ketlik, agar, toki, sikl) blok-sxema chizish.
Tugunlar: ('start',) ('end',) ('in', t) ('out', t) ('set', t) ('if', shart, [ha], [yo'q]) ('while', shart, [tana]) ('for', i, a, b, [tana])."""
from vis import svg, INK, ACC

GAP = 16


def esc(s):
    return str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def tl(s):
    return 7.2 * len(s)


DEFS = f'<defs><marker id="fa" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>'


def line(pts, arrow=True):
    d = 'M' + 'L'.join(f'{x:.0f} {y:.0f}' for x, y in pts)
    return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="1.4"{" marker-end=\"url(#fa)\"" if arrow else ""}/>'


def T(x, y, s, size=12, anchor='middle', fill=INK):
    return f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}">{esc(s)}</text>'


class Box:
    def __init__(self, kind, text):
        self.kind, self.text = kind, text
        self.w = max(110, tl(text) + 30); self.h = 30

    def draw(self, cx, y):
        w, h = self.w, self.h; x = cx - w / 2
        if self.kind in ('start', 'end'):
            s = f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="{h}" rx="15" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'
        elif self.kind in ('in', 'out'):
            s = f'<path d="M{x + 10:.0f} {y}h{w - 10:.0f}l-10 {h}h-{w - 10:.0f}z" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'
        else:
            s = f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="{h}" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'
        return s + T(cx, y + 20, self.text)


class Diamond:
    def __init__(self, text):
        self.text = text; self.w = max(130, tl(text) + 60); self.h = 46

    def draw(self, cx, y):
        hw = self.w / 2
        return f'<path d="M{cx:.0f} {y}l{hw:.0f} 23l-{hw:.0f} 23l-{hw:.0f} -23z" fill="#fff" stroke="{INK}" stroke-width="1.6"/>' + T(cx, y + 27, self.text)


class Seq:
    def __init__(self, items):
        self.items = items
        self.w = max(i.w for i in items); self.h = sum(i.h for i in items) + GAP * (len(items) - 1)
        # chap/o'ng chetga chiqish (sikl yo'llari uchun)
        self.l = max(getattr(i, 'l', i.w / 2) for i in items); self.r = max(getattr(i, 'r', i.w / 2) for i in items)

    def draw(self, cx, y):
        s = ''
        for k, it in enumerate(self.items):
            s += it.draw(cx, y); y += it.h
            if k < len(self.items) - 1:
                s += line([(cx, y), (cx, y + GAP)]); y += GAP
        return s


class If:
    def __init__(self, cond, yes, no):
        self.d = Diamond(cond); self.yes = Seq(yes); self.no = Seq(no) if no else None
        self.off_y = self.d.w / 2 + 10 if not self.no else max(self.yes.r + 20, self.d.w / 2 - 10)
        self.off_y = max(self.yes.r + 24, 70)
        self.off_n = (self.no.l + 24) if self.no else 0
        self.l = self.off_y + self.yes.l
        self.r = max(self.d.w / 2, (self.off_n + self.no.r) if self.no else self.d.w / 2 + 10)
        self.w = self.l + self.r
        bh = max(self.yes.h, self.no.h if self.no else 0)
        self.h = self.d.h + 18 + bh + 18

    def draw(self, cx, y):
        s = self.d.draw(cx, y); ym = y + 23
        yx = cx - self.off_y; yb = y + self.d.h + 18
        s += T(cx - self.d.w / 2 - 4, ym - 6, 'ha', 11, 'end', ACC)
        s += line([(cx - self.d.w / 2, ym), (yx, ym), (yx, yb)])
        s += self.yes.draw(yx, yb)
        yend = y + self.h - 8
        s += line([(yx, yb + self.yes.h), (yx, yend), (cx, yend)], arrow=False)
        s += T(cx + self.d.w / 2 + 4, ym - 6, "yo'q", 11, 'start', ACC)
        if self.no:
            nx = cx + self.off_n
            s += line([(cx + self.d.w / 2, ym), (nx, ym), (nx, yb)])
            s += self.no.draw(nx, yb)
            s += line([(nx, yb + self.no.h), (nx, yend), (cx, yend)], arrow=False)
        else:
            nx = cx + self.d.w / 2 + 10
            s += line([(cx + self.d.w / 2, ym), (nx, ym), (nx, yend), (cx, yend)], arrow=False)
        s += line([(cx, yend), (cx, y + self.h)], arrow=False)
        return s


class While:
    def __init__(self, cond, body):
        self.d = Diamond(cond); self.b = Seq(body)
        self.l = max(self.b.l, self.d.w / 2) + 22
        self.r = max(self.b.r, self.d.w / 2) + 26
        self.w = self.l + self.r
        self.h = 10 + self.d.h + 16 + self.b.h + 16 + 16

    def draw(self, cx, y):
        s = line([(cx, y), (cx, y + 10)], arrow=False); yd = y + 10
        s += self.d.draw(cx, yd); ym = yd + 23
        s += T(cx + 6, yd + self.d.h + 12, 'ha', 11, 'start', ACC)
        s += line([(cx, yd + self.d.h), (cx, yd + self.d.h + 16)])
        yb = yd + self.d.h + 16
        s += self.b.draw(cx, yb); ye = yb + self.b.h
        lx = cx - self.l + 6
        s += line([(cx, ye), (cx, ye + 10), (lx, ye + 10), (lx, y + 4), (cx - 2, y + 4)])
        rx = cx + self.r - 6
        s += T(cx + self.d.w / 2 + 4, ym - 6, "yo'q", 11, 'start', ACC)
        s += line([(cx + self.d.w / 2, ym), (rx, ym), (rx, y + self.h - 4), (cx, y + self.h - 4), (cx, y + self.h)], arrow=False)
        return s


def build(node):
    k = node[0]
    if k in ('start', 'end'):
        return Box(k, 'Boshlash' if k == 'start' else 'Tugash')
    if k in ('in', 'out', 'set'):
        return Box(k, node[1])
    if k == 'if':
        return If(node[1], [build(x) for x in node[2]], [build(x) for x in node[3]] if node[3] else None)
    if k == 'while':
        return While(node[1], [build(x) for x in node[2]])
    if k == 'for':
        v, a, b, body = node[1:]
        return Seq([Box('set', f'{v} ← {a}'), While(f'{v} ≤ {b}?', [build(x) for x in body] + [Box('set', f'{v} ← {v} + 1')])])
    raise ValueError(k)


def flowchart(prog):
    root = Seq([build(('start',))] + [build(x) for x in prog] + [build(('end',))])
    W = root.l + root.r + 20; cx = root.l + 10
    return svg(W, root.h + 12, DEFS + root.draw(cx, 6))
