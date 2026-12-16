"""HTML jadval (colspan/rowspan), ro'yxatlar va CSS float joylashuvi. Ko'rinish jadval joylashuv algoritmi bilan hisoblanib, SVG'da chiziladi."""
import random
from vis import svg, opts4, INK, FILL, ACC

SEC, TOP = '5. Grafika va veb', 'HTML / CSS'
M = "Veb-sahifaga jadvalli ma'lumotlarni joylashtirish: 7-sinf (2021), 30-dars, 128-bet; ro'yxatlar: 29-dars, 120-bet; Web-sahifaga ro'yxat va jadval: 9-sinf (2015), 59–60-darslar"
MC = "CSS: blok modeli va float xossasi — 7-sinf (2021), veb-texnologiyalar bo'limi; spetsifikatsiya: CSS bilan sahifa joylashuvi"


def layout(spec):
    """spec: qatorlar ro'yxati, har katak (matn, colspan, rowspan). Qaytaradi: [(r,c,rs,cs,txt)], ncols, nrows."""
    occ = {}; cells = []; bad = False
    for r, row in enumerate(spec):
        c = 0
        for txt, cs, rs in row:
            while (r, c) in occ:
                c += 1
            for dr in range(rs):
                for dc in range(cs):
                    if (r + dr, c + dc) in occ:
                        bad = True
                    occ[(r + dr, c + dc)] = 1
            cells.append((r, c, rs, cs, txt)); c += cs
    nc = max(c for _, c in occ) + 1; nr = max(r for r, _ in occ) + 1
    return cells, nc, nr, (-1 if bad else len(occ))


def valid(spec):
    cells, nc, nr, n = layout(spec)
    return n == nc * nr and nr == len(spec)   # to'liq to'rtburchak, ortiqcha qator yo'q


def key(spec):
    cells, *_ = layout(spec)
    return frozenset((r, c, rs, cs) for r, c, rs, cs, _ in cells)


def tsvg(spec, cw=46, ch=26):
    cells, nc, nr, _ = layout(spec)
    b = []
    for r, c, rs, cs, t in cells:
        b.append(f'<rect x="{4 + c * cw}" y="{4 + r * ch}" width="{cs * cw}" height="{rs * ch}" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
                 f'<text x="{4 + c * cw + cs * cw / 2}" y="{4 + r * ch + rs * ch / 2 + 5}" font-size="13" fill="{INK}" text-anchor="middle">{t}</text>')
    return svg(8 + nc * cw, 8 + nr * ch, ''.join(b))


def code(spec):
    out = ['<table border="1">']
    for row in spec:
        out.append('  <tr>')
        for t, cs, rs in row:
            a = (f' colspan="{cs}"' if cs > 1 else '') + (f' rowspan="{rs}"' if rs > 1 else '')
            out.append(f'    <td{a}>{t}</td>')
        out.append('  </tr>')
    out.append('</table>')
    return '\n'.join(out)


def rand_spec(rng):
    nc = rng.choice([3, 4]); nr = rng.choice([2, 3])
    for _ in range(500):
        occ = set(); rows = []; n = 1
        for r in range(nr):
            row = []; c = 0
            while c < nc:
                if (r, c) in occ:
                    c += 1; continue
                cs = rs = 1
                x = rng.random()
                if x < 0.25 and c + 1 < nc and (r, c + 1) not in occ:
                    cs = rng.choice([2, 2, 3]) if c + 2 < nc and (r, c + 2) not in occ else 2
                elif x < 0.45 and r + 1 < nr:
                    rs = rng.choice([2, nr - r]) if nr - r >= 2 else 1
                for dr in range(rs):
                    for dc in range(cs):
                        occ.add((r + dr, c + dc))
                row.append((str(n), cs, rs)); n += 1; c += cs
            rows.append(row)
        spans = sum(1 for row in rows for t, cs, rs in row if cs > 1 or rs > 1)
        if valid(rows) and 1 <= spans <= 3 and all(rows):
            return rows
    return None


def mutations(spec):
    out = []
    for i, row in enumerate(spec):
        for j, (t, cs, rs) in enumerate(row):
            for ncs, nrs in [(rs, cs), (cs + 1, rs), (cs, rs + 1), (max(1, cs - 1), rs), (cs, max(1, rs - 1))]:
                if (ncs, nrs) == (cs, rs):
                    continue
                s2 = [list(r) for r in spec]; s2[i][j] = (t, ncs, nrs)
                out.append(s2)
            # spanni boshqa katakka ko'chirish
            if (cs > 1 or rs > 1) and len(row) > 1:
                k = (j + 1) % len(row); t2, c2, r2 = row[k]
                s2 = [list(r) for r in spec]; s2[i][j] = (t, c2, r2); s2[i][k] = (t2, cs, rs); out.append(s2)
    return out


def renders_ok(s):
    try:
        cells, nc, nr, n = layout(s)
        return nr <= 4 and nc <= 5
    except Exception:
        return False


def table_items(rng, nA, nB):
    res = []; seen = set()
    while len(res) < nA:
        sp = rand_spec(rng)
        if not sp or key(sp) in seen:
            continue
        seen.add(key(sp))
        ws = []; ks = {key(sp)}
        muts = mutations(sp); rng.shuffle(muts)
        for m in muts:
            if renders_ok(m) and valid(m) and key(m) not in ks:
                ks.add(key(m)); ws.append(m)
            if len(ws) == 3:
                break
        if len(ws) < 3:
            continue
        allp = [sp] + ws; rng.shuffle(allp)
        res.append(dict(t='Y1', pre=True, q='Quyidagi HTML kod brauzerda qanday jadval hosil qiladi?\n' + code(sp), o=['A', 'B', 'C', 'D'], a=allp.index(sp),
                        os=[tsvg(s, 36, 24) for s in allp], h='colspan – katakni o\'ngga (ustunlar bo\'yicha) cho\'zadi; rowspan – pastga (qatorlar bo\'yicha) cho\'zadi.',
                        e='Har bir <tr> – bitta qator. colspan="n" katakni n ta ustunga, rowspan="n" esa n ta qatorga kengaytiradi; rowspan egallagan joy keyingi qatorda bo\'sh qoldiriladi va u qatordagi <td> lar o\'ngga suriladi.'))
    k = 0
    while k < nB:
        sp = rand_spec(rng)
        if not sp or key(sp) in seen:
            continue
        spans = [(i, j) for i, row in enumerate(sp) for j, (t, cs, rs) in enumerate(row) if cs > 1 or rs > 1]
        i, j = rng.choice(spans); t, cs, rs = sp[i][j]
        right = (f'colspan="{cs}"' if cs > 1 else '') + (' ' if cs > 1 and rs > 1 else '') + (f'rowspan="{rs}"' if rs > 1 else '')
        cands = {}
        for ccs, crs in [(1, 2), (2, 1), (1, 3), (3, 1), (2, 2)]:
            s2 = [list(r) for r in sp]; s2[i][j] = (t, ccs, crs)
            lab = (f'colspan="{ccs}"' if ccs > 1 else '') + (' ' if ccs > 1 and crs > 1 else '') + (f'rowspan="{crs}"' if crs > 1 else '')
            cands[lab] = s2
        cands[right] = sp
        bad = [lab for lab, s2 in cands.items() if lab != right and not (valid(s2) and key(s2) == key(sp))]
        if len(bad) < 3:
            continue
        seen.add(key(sp))
        o, a = opts4(rng, right, bad)
        cd = code(sp).replace(f'<td {right}>{t}</td>', f'<td ?>{t}</td>', 1)
        assert '?' in cd
        res.append(dict(t='Y1', pre=True, svg=tsvg(sp), q='Rasmdagi jadval hosil bo\'lishi uchun kodda «?» o\'rniga nima yozilishi kerak?\n' + cd, o=o, a=a,
                        h='colspan – ustunlar bo\'yicha, rowspan – qatorlar bo\'yicha birlashtirish.',
                        e=f'Rasmda «{t}» katagi {cs} ta ustun va {rs} ta qatorni egallaydi, shuning uchun {right} yoziladi.'))
        k += 1
    return res


ROMAN = ['i', 'ii', 'iii', 'iv', 'v', 'vi', 'vii', 'viii', 'ix', 'x']


def marker(typ, n):
    if typ == '1':
        return f'{n}.'
    if typ == 'a':
        return f'{chr(96 + n)}.'
    if typ == 'A':
        return f'{chr(64 + n)}.'
    if typ == 'i':
        return f'{ROMAN[n - 1]}.'
    return f'{ROMAN[n - 1].upper()}.'


def list_items(rng, n):
    fruits = ['Olma', 'Nok', 'Uzum', 'Anor', 'Behi', 'Shaftoli']
    res = []
    for _ in range(n):
        typ = rng.choice(['1', 'a', 'A', 'i', 'I']); st = rng.randint(2, 5); k = 3; its = rng.sample(fruits, k)
        attrs = (f' type="{typ}"' if typ != '1' else '') + f' start="{st}"'
        right = '  '.join(f'{marker(typ, st + j)} {t}' for j, t in enumerate(its))
        wr = ['  '.join(f'{marker(typ, 1 + j)} {t}' for j, t in enumerate(its)),
              '  '.join(f'{marker("1", st + j)} {t}' for j, t in enumerate(its)) if typ != '1' else '  '.join(f'{marker("A", st + j)} {t}' for j, t in enumerate(its)),
              '  '.join(f'{marker(typ, st + 1 + j)} {t}' for j, t in enumerate(its)),
              '  '.join(f'• {t}' for t in its)]
        o, a = opts4(rng, right, wr)
        cd = f'<ol{attrs}>\n' + '\n'.join(f'  <li>{t}</li>' for t in its) + '\n</ol>'
        res.append(dict(t='Y1', pre=True, q='Quyidagi kod brauzerda qanday ro\'yxat hosil qiladi? (elementlar bir qatorda ko\'rsatilgan)\n' + cd, o=o, a=a,
                        e=f'type="{typ}" belgilash turini ({ {"1": "arab raqamlari", "a": "kichik harflar", "A": "bosh harflar", "i": "kichik rim raqamlari", "I": "bosh rim raqamlari"}[typ] }), start="{st}" esa hisob {st}-belgidan boshlanishini bildiradi.'))
    return res


# ---------- CSS float ----------
def float_layout(boxes, W=300):
    """boxes: [(name, width, float)] – bitta qatorga sig'adi deb hisoblanadi. Chap floatlar chapdan, o'ng floatlar o'ngdan ketma-ket."""
    lx, rx = 0, W; pos = {}
    for n, w, f in boxes:
        if f == 'left':
            pos[n] = lx; lx += w
        else:
            rx -= w; pos[n] = rx
    return pos


COLS = {'A': '#4dabf7', 'B': '#ffa94d', 'C': '#69db7c', 'D': '#f783ac'}


def fsvg(boxes, pos, W=300, small=True):
    sc = 0.5 if small else 1
    b = [f'<rect x="2" y="2" width="{W * sc}" height="{70 * sc}" fill="#f8f9fa" stroke="#868e96"/>']
    for n, w, f in boxes:
        x = 2 + pos[n] * sc
        b.append(f'<rect x="{x}" y="{2 + 10 * sc}" width="{w * sc}" height="{50 * sc}" fill="{COLS[n]}" stroke="{INK}"/><text x="{x + w * sc / 2}" y="{2 + 40 * sc}" font-size="{14 if small else 18}" font-weight="bold" fill="{INK}" text-anchor="middle">{n}</text>')
    return svg(W * sc + 4, 70 * sc + 4, ''.join(b))


def css_items(rng, n):
    res = []; seen = set()
    while len(res) < n:
        k = rng.choice([3, 3, 4]); names = 'ABCD'[:k]
        ws = [rng.choice([50, 60, 70]) for _ in names]
        fl = [rng.choice(['left', 'right']) for _ in names]
        if len(set(fl)) == 1 and rng.random() < 0.6:
            continue
        boxes = list(zip(names, ws, fl))
        pos = float_layout(boxes)
        order = tuple(sorted(names, key=lambda x: pos[x]))
        if (order, tuple(fl)) in seen:
            continue
        seen.add((order, tuple(fl)))
        cand = {order}
        wrongs = []
        for alt in [[(nn, w, 'left') for nn, w, f in boxes], [(nn, w, 'right' if f == 'left' else 'left') for nn, w, f in boxes], list(reversed(boxes)),
                    [(nn, w, 'right') for nn, w, f in boxes], boxes[1:] + boxes[:1]]:
            p2 = float_layout(alt); o2 = tuple(sorted(names, key=lambda x: p2[x]))
            gaps = tuple(round(p2[x]) for x in o2)
            sig = (o2, gaps)
            if o2 not in cand and sig not in [s for s, _ in wrongs]:
                cand.add(o2); wrongs.append((sig, p2))
        if len(wrongs) < 3:
            continue
        opts = [pos] + [p for _, p in wrongs[:3]]; rng.shuffle(opts)
        css = '\n'.join(f'#{nn} {{ float: {f}; width: {w}px; }}' for nn, w, f in boxes)
        html = ''.join(f'<div id="{nn}">{nn}</div>' for nn in names)
        res.append(dict(t='Y1', pre=True, q=f'Konteyner kengligi 300px. Quyidagi CSS va HTML brauzerda qanday ko\'rinadi?\n{css}\n{html}', o=['A', 'B', 'C', 'D'], a=opts.index(pos),
                        os=[fsvg(boxes, p) for p in opts], h='float: left – blok chap chetga, oldingi chap floatdan keyin; float: right – o\'ng chetga, oldingi o\'ng floatdan chaproqqa joylashadi.',
                        e='Bloklar HTML tartibida joylashtiriladi. Chap floatlar chapdan o\'ngga, o\'ng floatlar esa o\'ngdan chapga tiziladi: birinchi «right» blok eng o\'ngda turadi. Natija: ' + ' '.join(order) + ' (chapdan o\'ngga).'))
    return res


def items(seed=29):
    rng = random.Random(seed)
    res = table_items(rng, 9, 8) + list_items(rng, 8)
    for r in res:
        r.update(m=M)
    css = css_items(rng, 10)
    for r in css:
        r.update(m=MC)
    res += css
    for r in res:
        r.update(sec=SEC, top=TOP, lvl="Qo'llash")
    return res


if __name__ == '__main__':
    print(len(items()))
