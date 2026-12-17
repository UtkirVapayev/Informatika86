"""Matn ichida berilgan jadvallarni («Jadval «oquvchi» (...): 1 Ali 9 85 ...;») SVG jadvalga aylantiradi. Qayta ishga tushirsa ham xavfsiz."""
import json, re, os
from vis import svg, INK

P = os.path.join(os.path.dirname(__file__), '../../web/data.json')
PAT = re.compile(r"Jadval «([^»]+)» \(([^)]*)\): (.*?)\. (So'rov natijasini toping:)\n", re.S)


def esc(s):
    return str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def table_svg(name, cols, rows):
    data = [cols] + rows
    w = [max(7 * len(str(r[c])) + 18, 40) for c in range(len(cols)) for r in data]
    w = [max(7 * len(str(r[c])) + 18 for r in data) for c in range(len(cols))]
    rh = 22; W = sum(w) + 4; H = 24 + rh * len(data) + 4
    b = [f'<rect x="2" y="2" width="{W - 4}" height="22" fill="#dbe4ff" stroke="{INK}"/><text x="8" y="17" font-size="12" font-weight="bold" fill="{INK}">{esc(name)} (jadval)</text>']
    for r, row in enumerate(data):
        x = 2; y = 24 + r * rh
        for c, v in enumerate(row):
            num = str(v).isdigit()
            b.append(f'<rect x="{x}" y="{y}" width="{w[c]}" height="{rh}" fill="{"#e9ecef" if r == 0 else "#fff"}" stroke="#adb5bd"/>')
            tx = x + w[c] - 7 if (num and r) else x + 7
            b.append(f'<text x="{tx}" y="{y + 15}" font-size="12"{" font-weight=\"bold\"" if r == 0 else ""} fill="{INK}" text-anchor="{"end" if (num and r) else "start"}">{esc(v)}</text>')
            x += w[c]
    return svg(W, H, ''.join(b))


def run():
    d = json.load(open(P)); n = 0
    for q in d:
        if q.get('hide'):
            continue
        m = PAT.match(q['q'])
        if not m:
            continue
        name, cols, body, _ = m.groups()
        cols = [c.strip() for c in cols.split(',')]
        rows = [r.split() for r in body.split('; ')]
        assert all(len(r) == len(cols) for r in rows), q['id']
        q['svg'] = table_svg(name, cols, rows)
        q['q'] = f"Rasmdagi «{name}» jadvali uchun quyidagi so'rov natijasini toping:\n" + q['q'][m.end():]
        q['pre'] = True
        n += 1
    json.dump(d, open(P, 'w'), ensure_ascii=False, separators=(',', ':'))
    print('jadvalga aylantirildi:', n)


if __name__ == '__main__':
    run()
