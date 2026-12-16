"""Rostlik jadvali rasmi -> qaysi formula mos. Formulalar jadvalni hisoblab tekshiriladi."""
import random, itertools
from vis import svg, opts4, INK, ACC
from gen_logic import rand_expr, sane, mutations, vars_of, table, txt, gates

SEC, TOP = '3. Mantiq va algoritmlar', 'Mantiq'
M = "Mantiqiy ifodalarning rostlik jadvalini tuzish: 9-sinf (2020), 4-dars, 11-bet; mantiqiy amallar: 8-sinf (2015), 4-dars, 22-bet"


def leaves(e):
    return 1 if isinstance(e, str) else sum(leaves(x) for x in e[1:])


def tsvg(vs, t):
    cols = vs + ['F']; cw, rh = 40, 22; W = cw * len(cols) + 4; rows = list(itertools.product([0, 1], repeat=len(vs)))
    b = [f'<rect x="2" y="2" width="{W - 4}" height="{rh}" fill="#e9ecef"/>']
    for c, n in enumerate(cols):
        b.append(f'<text x="{2 + c * cw + cw / 2}" y="{17}" font-size="13" font-weight="bold" fill="{ACC if n == "F" else INK}" text-anchor="middle">{n}</text>')
    for r, bits in enumerate(rows):
        for c, v in enumerate(list(bits) + [int(t[r])]):
            b.append(f'<text x="{2 + c * cw + cw / 2}" y="{2 + (r + 1) * rh + 16}" font-size="13" fill="{INK}" text-anchor="middle">{v}</text>')
    H = (len(rows) + 1) * rh + 4
    g = ''.join(f'M2 {2 + r * rh}H{W - 2}' for r in range(len(rows) + 2)) + ''.join(f'M{2 + c * cw} 2V{H - 2}' for c in range(len(cols) + 1))
    b.append(f'<path d="{g}" stroke="#adb5bd" fill="none"/><path d="M{2 + len(vs) * cw} 2V{H - 2}" stroke="{INK}" stroke-width="2"/>')
    return svg(W, H, ''.join(b))


def items(seed=11):
    rng = random.Random(seed); res = []; seen = set()
    while len(res) < 15:
        vs = ['A', 'B'] if len(res) < 6 else ['A', 'B', 'C']
        e = rand_expr(rng, vs, 2 if len(vs) == 2 else rng.choice([2, 3]))
        if vars_of(e) != set(vs) or leaves(e) != len(vs) or not sane(e) or not (2 <= gates(e) <= 4) or txt(e) in seen:
            continue
        t = table(e, vs)
        if len(set(t)) == 1:
            continue
        alts = [m for m in mutations(e, vs) if sane(m)]
        rng.shuffle(alts)
        ws, tabs = [], {t}
        for x in alts:
            tx = table(x, vs)
            if tx not in tabs and vars_of(x) and leaves(x) <= len(vs) + 1:
                tabs.add(tx); ws.append(txt(x))
        try:
            o, a = opts4(rng, txt(e), ws)
        except AssertionError:
            continue
        seen.add(txt(e))
        res.append(dict(t='Y1', q='Rasmdagi rostlik jadvali qaysi mantiqiy ifodaga mos keladi? (∧ – VA, ∨ – YOKI, ¬ – EMAS)', svg=tsvg(vs, t), o=o, a=a,
                        e=f'Har bir variantni jadvalning qatorlari bo\'yicha tekshiring. Faqat F = {txt(e)} barcha qatorlarda mos keladi (F ustuni: {t}). Qolgan formulalar kamida bitta qatorda boshqa qiymat beradi.'))
    for r in res:
        r.update(sec=SEC, top=TOP, m=M, lvl="Qo'llash")
    return res


if __name__ == '__main__':
    print(len(items()))
