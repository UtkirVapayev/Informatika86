"""Mantiqiy sxemalar (VA, YOKI, EMAS ventillari) savollari. Natija rostlik jadvalini hisoblash bilan tekshiriladi."""
import random, itertools
from vis import svg, opts4, INK, ACC

SEC, TOP = '3. Mantiq va algoritmlar', 'Mantiq'
M = "Mantiqiy elementlar va sxemalar: VA (kon'yunksiya), YOKI (diz'yunksiya), EMAS (inversiya), rostlik jadvali; 9-sinf (2020), 1–6-darslar, 5–16-betlar"
LEG = "(& – VA, 1 – YOKI, chiqishdagi doiracha – EMAS (inversiya). Kirishlar chapda, chiqish F o'ngda.)"


def ev(e, env):
    if isinstance(e, str):
        return env[e]
    if e[0] == 'NOT':
        return 1 - ev(e[1], env)
    a, b = ev(e[1], env), ev(e[2], env)
    return a & b if e[0] == 'AND' else a | b


def vars_of(e):
    return {e} if isinstance(e, str) else set().union(*(vars_of(x) for x in e[1:]))


def table(e, vs):
    return ''.join(str(ev(e, dict(zip(vs, bits)))) for bits in itertools.product([0, 1], repeat=len(vs)))


def txt(e, top=True):
    if isinstance(e, str):
        return e
    if e[0] == 'NOT':
        inner = e[1]
        return '¬' + (txt(inner, False) if isinstance(inner, str) or inner[0] == 'NOT' else '(' + txt(inner, True) + ')')
    op = ' ∧ ' if e[0] == 'AND' else ' ∨ '
    s = txt(e[1], False) + op + txt(e[2], False)
    return s if top else '(' + s + ')'


def rand_expr(rng, vs, depth):
    if depth == 0 or (depth < 3 and rng.random() < 0.25):
        v = rng.choice(vs)
        return ('NOT', v) if rng.random() < 0.3 else v
    if rng.random() < 0.18:
        return ('NOT', rand_expr(rng, vs, depth - 1))
    return (rng.choice(['AND', 'OR']), rand_expr(rng, vs, depth - 1), rand_expr(rng, vs, depth - 1))


def sane(e):
    if isinstance(e, str):
        return True
    if e[0] == 'NOT':
        return not (not isinstance(e[1], str) and e[1][0] == 'NOT') and sane(e[1])
    return e[1] != e[2] and sane(e[1]) and sane(e[2])


def mutations(e, vs):
    """Bitta o'zgartirish bilan hosil bo'ladigan barcha ifodalar."""
    out = []
    if isinstance(e, str):
        out.append(('NOT', e)); out += [v for v in vs if v != e]
        return out
    if e[0] == 'NOT':
        out.append(e[1]); out += [('NOT', m) for m in mutations(e[1], vs)]
        return out
    out.append(('OR' if e[0] == 'AND' else 'AND', e[1], e[2]))
    out.append(('NOT', e))
    out += [(e[0], m, e[2]) for m in mutations(e[1], vs)]
    out += [(e[0], e[1], m) for m in mutations(e[2], vs)]
    return out


def gates(e):
    return 0 if isinstance(e, str) else 1 + sum(gates(x) for x in e[1:])


def depth(e):
    return 0 if isinstance(e, str) else 1 + max(depth(x) for x in e[1:])


# ---------- chizish ----------
GW, GH, NH, COL, ROW = 34, 40, 28, 70, 34


def draw(e):
    leaves = []

    def lay(n, d):   # d – chiqishdan chuqurlik
        if isinstance(n, str):
            y = len(leaves) * ROW + 24; leaves.append((n, y)); return {'leaf': n, 'y': y}
        kids = [lay(k, d + 1) for k in n[1:]]
        y = sum(k['y'] for k in kids) / len(kids)
        return {'op': n[0], 'kids': kids, 'y': y, 'd': d}
    root = lay(e, 0)
    D = depth(e)
    W = 40 + (D + 1) * COL + 40; H = len(leaves) * ROW + 30
    def gx(d): return 40 + (D - d) * COL   # ventil chap qirrasi
    b = []

    def out_pt(nd):
        if 'leaf' in nd:
            return (26, nd['y'])
        x = gx(nd['d'])
        return (x + GW + (8 if nd['op'] == 'NOT' else 0), nd['y'])

    def rec(nd):
        if 'leaf' in nd:
            b.append(f'<text x="8" y="{nd["y"] + 5}" font-size="15" font-weight="bold" fill="{INK}">{nd["leaf"]}</text>')
            b.append(f'<circle cx="26" cy="{nd["y"]}" r="2.5" fill="{INK}"/>')
            return
        x = gx(nd['d']); y = nd['y']; h = NH if nd['op'] == 'NOT' else GH
        b.append(f'<rect x="{x}" y="{y - h / 2}" width="{GW}" height="{h}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
        b.append(f'<text x="{x + GW / 2}" y="{y + 6}" font-size="16" font-weight="bold" fill="{INK}" text-anchor="middle">{"&amp;" if nd["op"] == "AND" else "1"}</text>')
        if nd['op'] == 'NOT':
            b.append(f'<circle cx="{x + GW + 4}" cy="{y}" r="4" fill="#fff" stroke="{INK}" stroke-width="2"/>')
        n = len(nd['kids'])
        for i, k in enumerate(nd['kids']):
            rec(k)
            py = y if n == 1 else y - 10 + 20 * i
            sx, sy = out_pt(k)
            mx = x - 10 - (6 * i if n > 1 else 0)
            b.append(f'<path d="M{sx} {sy}H{mx}V{py}H{x}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    rec(root)
    ox, oy = out_pt(root)
    b.append(f'<path d="M{ox} {oy}H{W - 22}" stroke="{INK}" stroke-width="1.6"/><text x="{W - 18}" y="{oy + 5}" font-size="15" font-weight="bold" fill="{ACC}">F</text>')
    return svg(W, H, ''.join(b))


def items(seed=15):
    rng = random.Random(seed)
    res = []; seen = set()
    want = [('tab2', 6), ('tab3', 5), ('form', 8), ('inp', 6)]
    for kind, cnt in want:
        made = 0
        while made < cnt:
            vs = ['A', 'B'] if kind == 'tab2' else ['A', 'B', 'C']
            e = rand_expr(rng, vs, rng.choice([2, 3]) if kind != 'tab2' else 2)
            if vars_of(e) != set(vs) or not sane(e) or not (2 <= gates(e) <= 5) or txt(e) in seen:
                continue
            t = table(e, vs)
            if t in ('0' * len(t), '1' * len(t)):
                continue
            # boshqa ifodalar (chalg'ituvchilar)
            alts = [m for m in mutations(e, vs) if sane(m) and m != e]
            m2 = [mm for m in alts for mm in mutations(m, vs) if sane(mm) and mm != e]
            rng.shuffle(alts); rng.shuffle(m2); alts += m2
            hdr = ', '.join(vs)
            combos = [''.join(map(str, c)) for c in itertools.product([0, 1], repeat=len(vs))]
            if kind in ('tab2', 'tab3'):
                wr = [table(x, vs) for x in alts] + [t[::-1], ''.join('1' if ch == '0' else '0' for ch in t)]
                o, a = opts4(rng, t, [w for w in wr if w not in ('0' * len(t), '1' * len(t))])
                q = (f"Rasmdagi mantiqiy sxema uchun F ning qiymatlar ustunini toping. Kirishlar tartibi ({hdr}): {', '.join(combos)}.")
                ex = f"Har bir kirish to'plami uchun sxemani chapdan o'ngga hisoblang. Sxema F = {txt(e)} formulasiga mos; ustun: {t}."
            elif kind == 'form':
                good = [x for x in alts if table(x, vs) != t]
                ws, tabs = [], {t}
                for x in good:
                    if table(x, vs) not in tabs and gates(x) >= 2:
                        tabs.add(table(x, vs)); ws.append(txt(x))
                o, a = opts4(rng, txt(e), ws)
                q = "Rasmdagi mantiqiy sxema qaysi formulaga mos keladi? (∧ – VA, ∨ – YOKI, ¬ – EMAS)"
                ex = f"Sxemani chiqishdan kirishlarga qarab o'qing: oxirgi ventil – {'VA' if e[0] == 'AND' else 'YOKI' if e[0] == 'OR' else 'EMAS'}. Natija: F = {txt(e)}. Qolgan formulalarning rostlik jadvali boshqacha."
            else:
                ones = [c for c, v in zip(combos, t) if v == '1']; zeros = [c for c, v in zip(combos, t) if v == '0']
                if len(ones) != 1 and len(zeros) != 1:
                    if not (ones and len(zeros) >= 3):
                        continue
                if ones and len(zeros) >= 3:
                    r = rng.choice(ones); wr = rng.sample(zeros, 3); val = 1
                else:
                    continue
                f = lambda c: ', '.join(f'{v}={ch}' for v, ch in zip(vs, c))
                o, a = opts4(rng, f(r), [f(w) for w in wr])
                q = "Kirishlarning qaysi qiymatlarida rasmdagi sxema chiqishida F = 1 bo'ladi?"
                ex = f"Sxema F = {txt(e)} formulasiga mos. {f(r)} bo'lganda F = 1, qolgan variantlarda F = 0."
            seen.add(txt(e))
            res.append(dict(t='Y1', q=q, h=LEG, svg=draw(e), o=o, a=a, e=ex))
            made += 1
    for r in res:
        r.update(sec=SEC, top=TOP, m=M, lvl="Qo'llash")
    return res


if __name__ == '__main__':
    its = items(); print(len(its))
