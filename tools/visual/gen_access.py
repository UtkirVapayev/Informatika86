"""Access: jadval + so'rov konstruktori (Shart / yoki qatorlari, Like, Between, Or). Natija Python'da filtrlab hisoblanadi."""
import random, re, fnmatch
from vis import svg, opts4, INK, ACC

SEC, TOP = "4. Dasturlash va ma'lumotlar", "Ma'lumotlar bazasi (Access, SQL)"
M = "Ma'lumotlarni so'rovlar yordamida saralash: 11-sinf, 7-dars, 44-bet; MS Access 2010 da ma'lumotlar omborini hosil qilish: 10-sinf (2017), 30-dars, 67-bet"
FAM = ['Karimov', 'Aliyeva', 'Rahimov', 'Usmonova', 'Toshev', 'Nazarova', 'Ergashev', 'Saidova', 'Qodirov', 'Abdullayeva', 'Yusupov', 'Mirzayeva']
NAM = ['Akmal', 'Dilnoza', 'Botir', 'Sevara', 'Anvar', 'Madina', 'Sherzod', 'Nigora', 'Ulug\'bek', 'Kamola', 'Farrux', 'Aziza']
CITY = ['Toshkent', 'Samarqand', 'Buxoro', 'Andijon', 'Namangan', 'Xiva']


def esc(s):
    return str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')


def grid(x, y, rows, widths, hdr_rows=1, title=None, label_col=False):
    b = []; rh = 22
    if title:
        b.append(f'<rect x="{x}" y="{y}" width="{sum(widths)}" height="20" fill="#dbe4ff"/><text x="{x + 6}" y="{y + 14}" font-size="12" font-weight="bold" fill="{INK}">{esc(title)}</text>'); y += 20
    for r, row in enumerate(rows):
        cx = x
        for c, v in enumerate(row):
            fill = '#e9ecef' if r < hdr_rows or (label_col and c == 0) else '#fff'
            b.append(f'<rect x="{cx}" y="{y}" width="{widths[c]}" height="{rh}" fill="{fill}" stroke="#adb5bd"/>')
            bold = ' font-weight="bold"' if (r < hdr_rows or (label_col and c == 0)) else ''
            b.append(f'<text x="{cx + 5}" y="{y + 15}" font-size="11.5"{bold} fill="{INK}">{esc(v)}</text>')
            cx += widths[c]
        y += rh
    return ''.join(b), y


def tw(v):
    return 7 * len(str(v)) + 14


def make_table(rng, n=8):
    fams = rng.sample(FAM, n); nams = rng.sample(NAM, n)
    return [dict(Familiya=f, Ism=i, Shahar=rng.choice(CITY), Yosh=rng.randint(14, 18), Ball=rng.randint(55, 100)) for f, i in zip(fams, nams)]


FIELDS = ['Familiya', 'Ism', 'Shahar', 'Yosh', 'Ball']


def match(v, crit):
    c = crit.strip()
    m = re.fullmatch(r'Like "(.*)"', c)
    if m:
        return fnmatch.fnmatchcase(str(v).lower(), m.group(1).lower())
    m = re.fullmatch(r'Between (\d+) And (\d+)', c)
    if m:
        return int(m.group(1)) <= v <= int(m.group(2))
    if ' Or ' in c:
        return any(match(v, p) for p in c.split(' Or '))
    m = re.fullmatch(r'(>=|<=|<>|>|<|=)?\s*"?([^"]*)"?', c)
    op, val = m.group(1) or '=', m.group(2)
    if isinstance(v, int):
        val = int(val)
    return {'=': v == val, '<>': v != val, '>': v > val, '<': v < val, '>=': v >= val, '<=': v <= val}[op]


def run(rows, crit_rows):
    """crit_rows: [{field: crit}] – bir qatordagilar VA, qatorlar o'rtasida YOKI."""
    return [r for r in rows if any(all(match(r[f], c) for f, c in cr.items()) for cr in crit_rows if cr)]


def rand_crit(rng, rows, field):
    if field in ('Familiya', 'Ism'):
        k = rng.choice(['start', 'end', 'contains'])
        vals = [r[field] for r in rows]
        if k == 'start':
            ch = rng.choice([v[0] for v in vals]); return f'Like "{ch}*"'
        if k == 'end':
            return rng.choice(['Like "*ov"', 'Like "*eva"', 'Like "*a"'])
        ch = rng.choice('aeiour'); return f'Like "*{ch}*"'
    if field == 'Shahar':
        a, b = rng.sample(sorted({r['Shahar'] for r in rows}), 2) if len({r['Shahar'] for r in rows}) > 1 else (CITY[0], CITY[1])
        return rng.choice([f'"{a}"', f'"{a}" Or "{b}"', f'<>"{a}"', 'Like "*an*"'])
    if field == 'Yosh':
        return rng.choice(['>=16', '<16', 'Between 15 And 17', '17'])
    return rng.choice(['>=80', '>75', '<70', 'Between 70 And 90'])


def query_svg(rows, design):
    """design: [(field, show, crit_row0, crit_row1)]"""
    cols = FIELDS
    data = [cols] + [[r[c] for c in cols] for r in rows]
    w1 = [max(tw(x[i]) for x in data) for i in range(len(cols))]
    t1, y1 = grid(2, 2, data, w1, title="O'quvchilar (jadval)")
    lab = ['Maydon:', 'Jadval:', 'Saralash:', 'Chiqarish:', 'Shart:', 'yoki:']
    qrows = [[lab[0]] + [d[0] for d in design], [lab[1]] + ["O'quvchilar"] * len(design), [lab[2]] + [d[4] if len(d) > 4 else '' for d in design],
             [lab[3]] + ['☑' if d[1] else '☐' for d in design], [lab[4]] + [d[2] for d in design], [lab[5]] + [d[3] for d in design]]
    w2 = [70] + [max(92, max(tw(qrows[r][i + 1]) for r in range(6))) for i in range(len(design))]
    t2, y2 = grid(2, y1 + 14, qrows, w2, hdr_rows=0, title="So'rov konstruktori", label_col=True)
    W = max(sum(w1), sum(w2)) + 6
    return svg(W, y2 + 4, t1 + t2)


def items(seed=30):
    rng = random.Random(seed); res = []; tries = 0
    while len(res) < 15:
        tries += 1
        rows = make_table(rng)
        mode = rng.choice(['one', 'and', 'or', 'like'])
        if mode == 'like':
            f = rng.choice(['Familiya', 'Ism']); c = rand_crit(rng, rows, f); design = ([('Familiya', True, c, ''), ('Ball', True, '', '')] if f == 'Familiya' else [('Familiya', True, '', ''), ('Ism', True, c, '')]); crit = [{f: c}]
        elif mode == 'one':
            f = rng.choice(['Shahar', 'Yosh', 'Ball']); c = rand_crit(rng, rows, f); design = [('Familiya', True, '', ''), (f, True, c, '')]; crit = [{f: c}]
        elif mode == 'and':
            f1, f2 = rng.sample(['Shahar', 'Yosh', 'Ball'], 2); c1, c2 = rand_crit(rng, rows, f1), rand_crit(rng, rows, f2)
            design = [('Familiya', True, '', ''), (f1, True, c1, ''), (f2, True, c2, '')]; crit = [{f1: c1, f2: c2}]
        else:
            f1, f2 = rng.sample(['Shahar', 'Yosh', 'Ball', 'Ism'], 2); c1, c2 = rand_crit(rng, rows, f1), rand_crit(rng, rows, f2)
            design = [('Familiya', True, '', ''), (f1, True, c1, ''), (f2, True, '', c2)]; crit = [{f1: c1}, {f2: c2}]
        out = run(rows, crit)
        if not (1 <= len(out) <= 6):
            continue
        # chalg'ituvchilar: VA/YOKI almashtirilgan, Like/teskari va h.k.
        if len(crit) == 2:
            alt = run(rows, [dict(**crit[0], **crit[1])])
        elif len(crit[0]) == 2:
            (a1, b1), (a2, b2) = crit[0].items(); alt = run(rows, [{a1: b1}, {a2: b2}])
        else:
            (a1, b1), = crit[0].items(); alt = [r for r in rows if r not in out]
        kind = 'count' if len(res) % 2 == 0 else 'list'
        if kind == 'count':
            right = str(len(out)); wr = [str(len(alt)), str(len(out) + 1), str(len(out) - 1), str(len(rows) - len(out)), str(len(out) + 2)]
            q = "Rasmdagi so'rov bajarilganda natijada nechta yozuv (qator) chiqadi?"
        else:
            names = lambda L: ', '.join(r['Familiya'] for r in L) or '—'
            right = names(out); others = [names(alt), names([r for r in rows if r not in out][:len(out)]), names(out[:-1]) if len(out) > 1 else names(alt[:1] + out),
                                          names(out + [r for r in rows if r not in out][:1])]
            wr = [w for w in others if w != right and w != '—']
            q = "Rasmdagi so'rov natijasida qaysi o'quvchilarning familiyalari chiqadi?"
        try:
            o, a = opts4(rng, right, wr)
        except AssertionError:
            continue
        crit_txt = '; '.join(' VA '.join(f'{f} {c}' for f, c in cr.items()) for cr in crit)
        res.append(dict(t='Y1', q=q, svg=query_svg(rows, design), o=o, a=a,
                        h="«Shart» qatoridagi shartlar bir vaqtda (VA) bajarilishi kerak; «yoki» qatoridagi shart alohida (YOKI) tekshiriladi. Like \"A*\" – A bilan boshlanadi, \"*ov\" – ov bilan tugaydi, \"*a*\" – ichida a bor.",
                        e=f'Shartlar: {crit_txt}' + (' (har xil qatorlarda — YOKI)' if len(crit) == 2 else (' (bir qatorda — VA)' if len(crit[0]) == 2 else '')) + f'. Mos yozuvlar: {", ".join(r["Familiya"] for r in out)} — {len(out)} ta.'))
    for r in res:
        r.update(sec=SEC, top=TOP, m=M, lvl="Qo'llash")
    return res


if __name__ == '__main__':
    print(len(items()))
