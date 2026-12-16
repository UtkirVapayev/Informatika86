"""Robot ijrochisi (katakli maydon, devorlar, sikl/shart) savollari. Javoblar simulyatsiya bilan hisoblanadi."""
import random
from vis import svg, opts4, INK, ACC, FILL

SEC, TOP = '3. Mantiq va algoritmlar', 'Algoritmlar'
M = "Ijrochilar (Robot): buyruqlar tizimi, «toki ... bajar» sikli va «agar ... u holda» sharti; algoritmlar, 9-sinf (2020), 18–46-betlar"
DIRS = {'yuqoriga': (-1, 0), 'pastga': (1, 0), 'chapga': (0, -1), "o'ngga": (0, 1)}
SIDE = {'yuqorida': 'yuqoriga', 'pastda': 'pastga', 'chapda': 'chapga', "o'ngda": "o'ngga"}
LEG = ("Buyruqlar: yuqoriga, pastga, chapga, o'ngga – bir katak yurish; bo'ya – turgan katakni bo'yash. "
       "Shartlar: «o'ngda erkin», «pastda devor» va h.k. (devor – qalin chiziq). Robot devorga urilsa, dastur to'xtaydi (xato).")
COLS = 'ABCDEFGHIJ'


class Crash(Exception):
    pass


class Field:
    def __init__(self, R, C, walls):
        self.R, self.C, self.walls = R, C, set(walls)  # devor: frozenset({(r,c),(r2,c2)})

    def free(self, r, c, d):
        dr, dc = DIRS[d]; r2, c2 = r + dr, c + dc
        if not (0 <= r2 < self.R and 0 <= c2 < self.C):
            return False
        return frozenset({(r, c), (r2, c2)}) not in self.walls


def run(field, prog, start, limit=400):
    r, c = start; painted = set(); steps = 0

    def cond(cd):
        side, kind = cd
        f = field.free(r, c, SIDE[side])
        return f if kind == 'erkin' else not f

    def ex(block):
        nonlocal r, c, steps
        for st in block:
            steps += 1
            if steps > limit:
                raise Crash('cheksiz')
            if st[0] == 'cmd':
                if st[1] == "bo'ya":
                    painted.add((r, c))
                else:
                    if not field.free(r, c, st[1]):
                        raise Crash('devor')
                    dr, dc = DIRS[st[1]]; r += dr; c += dc
            elif st[0] == 'while':
                while cond(st[1]):
                    ex(st[2]); steps += 1
                    if steps > limit:
                        raise Crash('cheksiz')
            elif st[0] == 'if':
                if cond(st[1]):
                    ex(st[2])
            elif st[0] == 'rep':
                for _ in range(st[1]):
                    ex(st[2])
    ex(prog)
    return painted, (r, c)


def fmt(prog, ind=0):
    out = []
    p = '  ' * ind
    for st in prog:
        if st[0] == 'cmd':
            out.append(p + st[1])
        elif st[0] == 'while':
            out.append(f'{p}sikl toki {st[1][0]} {st[1][1]}'); out += fmt(st[2], ind + 1); out.append(p + 'sikl tamom')
        elif st[0] == 'if':
            out.append(f'{p}agar {st[1][0]} {st[1][1]} u holda'); out += fmt(st[2], ind + 1); out.append(p + 'tamom')
        elif st[0] == 'rep':
            out.append(f'{p}takrorla {st[1]} marta'); out += fmt(st[2], ind + 1); out.append(p + 'tamom')
    return out


def cell(rc):
    return f'{COLS[rc[1]]}{rc[0] + 1}'


def draw(field, start, painted=(), robot=True, cs=26, small=False):
    R, C = field.R, field.C
    lx = 0 if small else 16; ty = 0 if small else 16
    W = lx + C * cs + 4; H = ty + R * cs + 4
    b = ''
    for (r, c) in painted:
        b += f'<rect x="{lx + 2 + c * cs}" y="{ty + 2 + r * cs}" width="{cs}" height="{cs}" fill="{FILL}"/>'
    g = ''.join(f'M{lx + 2 + c * cs} {ty + 2}V{ty + 2 + R * cs}' for c in range(1, C)) + ''.join(f'M{lx + 2} {ty + 2 + r * cs}H{lx + 2 + C * cs}' for r in range(1, R))
    b += f'<path d="{g}" stroke="#adb5bd" stroke-width="1"/>'
    w = ''
    for e in field.walls:
        (r1, c1), (r2, c2) = sorted(e)
        if r1 == r2:   # vertikal devor (chap-o'ng qo'shnilar orasida)
            x = lx + 2 + c2 * cs; w += f'M{x} {ty + 2 + r1 * cs}V{ty + 2 + (r1 + 1) * cs}'
        else:
            y = ty + 2 + r2 * cs; w += f'M{lx + 2 + c1 * cs} {y}H{lx + 2 + (c1 + 1) * cs}'
    if w:
        b += f'<path d="{w}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
    b += f'<rect x="{lx + 2}" y="{ty + 2}" width="{C * cs}" height="{R * cs}" fill="none" stroke="{INK}" stroke-width="4"/>'
    if robot:
        r, c = start
        b += f'<circle cx="{lx + 2 + c * cs + cs / 2}" cy="{ty + 2 + r * cs + cs / 2}" r="{cs * 0.32}" fill="{ACC}"/><text x="{lx + 2 + c * cs + cs / 2}" y="{ty + 2 + r * cs + cs / 2 + 4}" font-size="11" font-weight="bold" fill="#fff" text-anchor="middle">R</text>'
    if not small:
        b += ''.join(f'<text x="{lx + 2 + c * cs + cs / 2}" y="12" font-size="11" fill="{INK}" text-anchor="middle">{COLS[c]}</text>' for c in range(C))
        b += ''.join(f'<text x="8" y="{ty + 2 + r * cs + cs / 2 + 4}" font-size="11" fill="{INK}" text-anchor="middle">{r + 1}</text>' for r in range(R))
    return svg(W, H, b)


def rand_field(rng):
    R, C = rng.choice([(5, 7), (6, 7), (5, 8), (6, 8)])
    walls = set()
    for _ in range(rng.randint(2, 4)):  # devor bo'laklari
        if rng.random() < 0.5:   # gorizontal devor: r va r+1 qatorlar orasida, c..c+L
            r = rng.randrange(0, R - 1); c = rng.randrange(0, C - 2); L = rng.randint(2, 4)
            for k in range(c, min(C, c + L)):
                walls.add(frozenset({(r, k), (r + 1, k)}))
        else:
            c = rng.randrange(0, C - 1); r = rng.randrange(0, R - 2); L = rng.randint(2, 4)
            for k in range(r, min(R, r + L)):
                walls.add(frozenset({(k, c), (k, c + 1)}))
    return Field(R, C, walls)


MOVES = list(DIRS)
SIDES = list(SIDE)


def rand_prog(rng):
    def body(n):
        b = []
        for _ in range(n):
            b.append(('cmd', rng.choice(MOVES + ["bo'ya", "bo'ya"])))
        return b
    shape = rng.choice(['w', 'ww', 'wif', 'rep_w', 'w_last'])
    if shape == 'w':
        d = rng.choice(MOVES); side = [k for k, v in SIDE.items() if v == d][0]
        return [('while', (side, 'erkin'), rng.choice([[('cmd', "bo'ya"), ('cmd', d)], [('cmd', d), ('cmd', "bo'ya")]]))]
    if shape == 'w_last':
        d = rng.choice(MOVES); side = [k for k, v in SIDE.items() if v == d][0]
        return [('while', (side, 'erkin'), [('cmd', "bo'ya"), ('cmd', d)]), ('cmd', "bo'ya")]
    if shape == 'ww':
        d1, d2 = rng.sample(MOVES, 2)
        s1 = [k for k, v in SIDE.items() if v == d1][0]; s2 = [k for k, v in SIDE.items() if v == d2][0]
        return [('while', (s1, 'erkin'), [('cmd', d1)]), ('while', (s2, 'erkin'), [('cmd', "bo'ya"), ('cmd', d2)])]
    if shape == 'wif':
        d = rng.choice(MOVES); side = [k for k, v in SIDE.items() if v == d][0]
        cs = rng.choice([s for s in SIDES if SIDE[s] not in (d,)])
        return [('while', (side, 'erkin'), [('cmd', d), ('if', (cs, rng.choice(['devor', 'erkin'])), [('cmd', "bo'ya")])])]
    # rep_w
    d1, d2 = rng.sample(MOVES, 2)
    s1 = [k for k, v in SIDE.items() if v == d1][0]
    return [('rep', rng.randint(2, 3), [('while', (s1, 'erkin'), [('cmd', "bo'ya"), ('cmd', d1)]), ('cmd', d2)])]


def mutate(prog, rng):
    """Kichik o'zgartirish: shartdagi tomon/tur, buyruq tartibi."""
    import copy
    p = copy.deepcopy(prog)
    nodes = []

    def walk(b):
        for i, st in enumerate(b):
            nodes.append((b, i))
            if st[0] in ('while', 'if', 'rep'):
                walk(st[2])
    walk(p)
    b, i = rng.choice(nodes); st = b[i]
    if st[0] in ('while', 'if') and rng.random() < 0.6:
        side, kind = st[1]
        if st[0] == 'if' and rng.random() < 0.5:
            b[i] = (st[0], (side, 'erkin' if kind == 'devor' else 'devor'), st[2])
        else:
            b[i] = (st[0], (rng.choice(SIDES), kind), st[2])
    elif st[0] in ('while', 'if', 'rep') and len(st[2]) >= 2:
        nb = st[2][:]; nb.reverse(); b[i] = (st[0], st[1], nb)
    elif st[0] == 'rep':
        b[i] = ('rep', st[1] + rng.choice([-1, 1]), st[2])
    else:
        b.insert(i, ('cmd', "bo'ya"))
    return p


def items(seed=21):
    rng = random.Random(seed)
    res = []; want = {'pic': 10, 'cnt': 8, 'pos': 7}; have = dict.fromkeys(want, 0)
    tries = 0
    while any(have[k] < want[k] for k in want):
        tries += 1; assert tries < 50000
        f = rand_field(rng); start = (rng.randrange(f.R), rng.randrange(f.C)); prog = rand_prog(rng)
        try:
            painted, end = run(f, prog, start)
        except Crash:
            continue
        if not (3 <= len(painted) <= 14) or end == start:
            continue
        # devor rol o'ynashi kerak: devorsiz maydonda natija boshqacha bo'lsin
        try:
            p0, _ = run(Field(f.R, f.C, set()), prog, start)
        except Crash:
            p0 = None
        if p0 == painted:
            continue
        kind = [k for k in want if have[k] < want[k]][0]
        code = '\n'.join(fmt(prog))
        if kind == 'pic':
            outs = []; seen = {frozenset(painted)}
            for _ in range(200):
                mp = mutate(prog, rng)
                try:
                    pp, _ = run(f, mp, start)
                except Crash:
                    continue
                if pp and frozenset(pp) not in seen:
                    seen.add(frozenset(pp)); outs.append(pp)
                if len(outs) == 3:
                    break
            if len(outs) < 3:
                continue
            allp = [painted] + outs; rng.shuffle(allp)
            res.append(dict(t='Y1', pre=True,
                            q="Robot rasmdagi maydonda (R – boshlang'ich joyi) quyidagi dasturni bajardi. Qaysi rasmda bo'yalgan kataklar to'g'ri ko'rsatilgan?\n" + code, h=LEG,
                            svg=draw(f, start), o=['A', 'B', 'C', 'D'], a=allp.index(painted),
                            os=[draw(f, start, p, robot=False, cs=18, small=True) for p in allp],
                            e=f"Dasturni qadamma-qadam bajaring va har sikl oldidan shartni tekshiring. Robot {len(painted)} ta katakni bo'yaydi: {', '.join(sorted(cell(x) for x in painted))}; oxirida {cell(end)} katakda to'xtaydi."))
        elif kind == 'cnt':
            n = len(painted)
            o, a = opts4(rng, str(n), [str(n + 1), str(n - 1), str(n + 2), str(n - 2)])
            res.append(dict(t='Y1', pre=True, q="Robot rasmdagi maydonda (R – boshlang'ich joyi) quyidagi dasturni bajardi. Nechta katak bo'yaladi?\n" + code, h=LEG,
                            svg=draw(f, start), o=o, a=a,
                            e=f"Bo'yalgan kataklar: {', '.join(sorted(cell(x) for x in painted))} – jami {n} ta. Sikl sharti har aylanishdan oldin tekshiriladi, shuning uchun oxirgi katakni bo'yash-bo'yamaslikka e'tibor bering."))
        else:
            right = cell(end)
            nb = [(end[0] + dr, end[1] + dc) for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (-1, -1)]]
            wr = [cell(x) for x in nb if 0 <= x[0] < f.R and 0 <= x[1] < f.C] + [cell(start)]
            o, a = opts4(rng, right, wr)
            res.append(dict(t='Y1', pre=True, q="Robot rasmdagi maydonda (R – boshlang'ich joyi) quyidagi dasturni bajardi. Robot qaysi katakda to'xtaydi? (ustun harfi + qator raqami)\n" + code, h=LEG,
                            svg=draw(f, start), o=o, a=a,
                            e=f"Robot {cell(start)} dan boshlaydi va dasturni bajargach {right} katakda to'xtaydi. Har siklda devorni tekshiring: devor yoki maydon chegarasi kelganda sikl tugaydi."))
        have[kind] += 1
    for r in res:
        r.update(sec=SEC, top=TOP, m=M, lvl="Qo'llash")
    return res


if __name__ == '__main__':
    its = items(); print(len(its))
