"""4-bosqich: papkalar daraxti, tarmoq topologiyasi, SmartArt turlari, qurilmalar, Word formatlash, PowerPoint maketlari,
Access obyektlari va bog'lanishlar, HTML forma elementlari, grafik muharrir asboblari.
Barcha rasmlar shu faylda chiziladi (o'zimizning soddalashtirilgan belgilar); hisoblanadigan javoblar kod bilan topiladi."""
import random, math, fnmatch
from vis import svg, opts4, INK, ACC, FILL

E = lambda s: str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
GR = '#adb5bd'


def T(x, y, s, size=12, anchor='start', fill=INK, bold=False):
    return f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{" font-weight=\"bold\"" if bold else ""}>{E(s)}</text>'


# ================= 1. Papkalar daraxti =================
def folder_icon(x, y):
    return f'<path d="M{x} {y + 3}h6l2 2h8v9h-16z" fill="#ffd43b" stroke="#c99a00"/>'


def file_icon(x, y):
    return f'<path d="M{x + 2} {y + 1}h8l4 4v10h-12z" fill="#fff" stroke="#868e96"/>'


def tree_svg(tree):
    """tree: (name, [children]) – papka; str – fayl."""
    rows = []

    def walk(node, d):
        if isinstance(node, str):
            rows.append((d, node, False)); return
        rows.append((d, node[0], True))
        for c in node[1]:
            walk(c, d + 1)
    walk(tree, 0)
    b = []; rh = 22
    for i, (d, name, isdir) in enumerate(rows):
        x = 8 + d * 22; y = 6 + i * rh
        if d > 0:
            b.append(f'<path d="M{x - 12} {y + 10}h10" stroke="{GR}"/>')
        b.append(folder_icon(x, y + 2) if isdir else file_icon(x, y + 2))
        b.append(T(x + 22, y + 15, name, 12, bold=isdir))
    # vertikal chiziqlar
    for i, (d, name, isdir) in enumerate(rows):
        if isdir:
            last = i
            for j in range(i + 1, len(rows)):
                if rows[j][0] <= d:
                    break
                if rows[j][0] == d + 1:
                    last = j
            if last > i:
                x = 8 + d * 22 + 10
                b.append(f'<path d="M{x} {6 + i * rh + 18}V{6 + last * rh + 12}" stroke="{GR}"/>')
    W = max(8 + d * 22 + 30 + 7 * len(n) for d, n, _ in rows) + 10
    return svg(W, 10 + len(rows) * rh, ''.join(b))


def paths(node, pre):
    if isinstance(node, str):
        return [(pre + '\\' + node, node)]
    out = []
    for c in node[1]:
        out += paths(c, pre + '\\' + node[0] if pre else node[0])
    return out


def rand_tree(rng):
    grades = rng.sample(['5-sinf', '6-sinf', '7-sinf', '8-sinf', '9-sinf'], 2)
    files = ['dars1.docx', 'dars2.docx', 'test.xlsx', 'rasm.png', 'taqdimot.pptx', 'reja.docx', 'baho.xlsx', 'video.mp4', 'logo.png', 'savol.txt']
    rng.shuffle(files)
    sub = lambda n: [rng.choice(['Informatika', 'Matematika', 'Fizika'])] if False else None
    t = ('D:', [('Maktab', [(grades[0], [('Informatika', files[0:2]), files[2]]), (grades[1], [('Informatika', files[3:5]), ('Fizika', files[5:6])]), files[6]]), ('Shaxsiy', files[7:9])])
    return t


def tree_items(rng, n):
    out = []
    while len(out) < n:
        t = rand_tree(rng); ps = paths(t, '')
        if len(out) % 2 == 0:
            full, name = rng.choice(ps)
            parts = full.split('\\')
            wr = ['\\'.join(parts[:-2] + [parts[-1]]), '\\'.join(parts[1:]), '\\'.join([parts[0]] + parts[2:]) if len(parts) > 3 else '\\'.join(parts[:-1]),
                  '\\'.join(parts[:-1] + ['Informatika', parts[-1]]) if parts[-2] != 'Informatika' else '\\'.join(parts[:-2] + ['Fizika', parts[-1]])]
            try:
                o, a = opts4(rng, full, wr)
            except AssertionError:
                continue
            out.append(dict(t='Y1', q=f'Rasmda papkalar daraxti berilgan. «{name}» faylining to\'liq yo\'li (manzili) qaysi?', svg=tree_svg(t), o=o, a=a,
                            e=f'Yo\'l diskdan boshlab har bir papka orqali faylgacha yoziladi va «\\» bilan ajratiladi: {full}.'))
        else:
            mask = rng.choice(['*.docx', '*.png', '*.xlsx', 'd*.*', '*.pp*', '?a*.*'])
            folder = rng.choice(['Maktab', 'D:'])
            hits = [p for p, nm in ps if fnmatch.fnmatchcase(nm, mask) and (folder + '\\' in p or folder == 'D:')]
            if not hits:
                continue
            right = str(len(hits))
            direct = [p for p in hits if p.count('\\') == (1 if folder == 'D:' else 2)]
            wr = [str(len(direct)), str(len(hits) + 1), str(len(hits) - 1) if len(hits) > 1 else '3', str(len([nm for _, nm in ps if fnmatch.fnmatchcase(nm, mask)]) + 2)]
            try:
                o, a = opts4(rng, right, wr)
            except AssertionError:
                continue
            out.append(dict(t='Y1', q=f'«{folder}» {"diski" if folder == "D:" else "papkasi"}da barcha ichki papkalar bilan birga «{mask}» shabloni bo\'yicha qidiruv o\'tkazildi. Nechta fayl topiladi?',
                            svg=tree_svg(t), o=o, a=a, h='«*» – istalgan sondagi belgilar, «?» – bitta belgi.',
                            e=f'Ichki papkalar ham qidiriladi. Mos fayllar: {", ".join(p.split(chr(92))[-1] for p in hits)} – {len(hits)} ta.'))
    for x in out:
        x.update(sec='2. Kompyuter tizimlari va ofis', top="Apparat va dasturiy ta'minot, OT", m="Fayl tizimi, papkalar va fayl yo'li: 5–6-sinf darsliklari, operatsion tizim bo'limi")
    return out


# ================= 2. Topologiya =================
def pc(x, y):
    return f'<rect x="{x - 11}" y="{y - 8}" width="22" height="15" rx="2" fill="#e7f5ff" stroke="{INK}"/><path d="M{x - 6} {y + 10}h12" stroke="{INK}"/>'


def hubdev(x, y):
    return f'<rect x="{x - 16}" y="{y - 8}" width="32" height="16" rx="3" fill="{ACC}"/>'


def topo_svg(kind, n=6):
    W, H = 240, 170; cx, cy, r = 120, 88, 62; b = []
    pts = [(cx + r * math.cos(2 * math.pi * i / n - math.pi / 2), cy + r * math.sin(2 * math.pi * i / n - math.pi / 2)) for i in range(n)]
    if kind == 'star':
        b += [f'<path d="M{cx} {cy}L{x:.0f} {y:.0f}" stroke="{INK}" stroke-width="1.5"/>' for x, y in pts]; b.append(hubdev(cx, cy))
    elif kind == 'ring':
        b.append(f'<path d="M{"L".join(f"{x:.0f} {y:.0f}" for x, y in pts)}Z" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    elif kind == 'mesh':
        b += [f'<path d="M{pts[i][0]:.0f} {pts[i][1]:.0f}L{pts[j][0]:.0f} {pts[j][1]:.0f}" stroke="{INK}" stroke-width="1.2"/>' for i in range(n) for j in range(i + 1, n)]
    elif kind == 'bus':
        H = 120; xs = [30 + i * 36 for i in range(n)]
        b.append(f'<path d="M14 60H226" stroke="{INK}" stroke-width="3"/><rect x="10" y="55" width="5" height="10" fill="{INK}"/><rect x="225" y="55" width="5" height="10" fill="{INK}"/>')
        for i, x in enumerate(xs):
            y = 28 if i % 2 == 0 else 92
            b.append(f'<path d="M{x} 60V{y}" stroke="{INK}" stroke-width="1.5"/>'); b.append(pc(x, y))
        return svg(W, H, ''.join(b))
    elif kind == 'tree':
        b.append(hubdev(120, 20))
        for hx in (60, 180):
            b.append(f'<path d="M120 20L{hx} 75" stroke="{INK}" stroke-width="1.5"/>')
            for k in (-30, 0, 30):
                b.append(f'<path d="M{hx} 75L{hx + k} 140" stroke="{INK}" stroke-width="1.5"/>'); b.append(pc(hx + k, 140))
            b.append(hubdev(hx, 75))
        return svg(W, 160, ''.join(b))
    b += [pc(x, y) for x, y in pts]
    return svg(W, H, ''.join(b))


TOPN = {'star': 'yulduz', 'ring': 'halqa', 'bus': 'shina', 'mesh': "to'liq bog'langan (to'rsimon)", 'tree': 'daraxt (ierarxik)'}


def topo_items(rng):
    out = []
    for k in ['star', 'ring', 'bus', 'mesh', 'tree']:
        o, a = opts4(rng, TOPN[k], [v for kk, v in TOPN.items() if kk != k])
        out.append(dict(t='Y1', q='Rasmda qaysi tarmoq topologiyasi tasvirlangan? (to\'q sariq – kommutator, ko\'k – kompyuterlar)', svg=topo_svg(k), o=o, a=a,
                        e={'star': 'Barcha kompyuterlar markaziy qurilmaga (kommutatorga) alohida kabel bilan ulangan – yulduz.', 'ring': 'Har bir kompyuter ikki qo\'shnisiga ulangan, yopiq zanjir – halqa.',
                           'bus': 'Barcha kompyuterlar bitta umumiy kabelga (magistralga) ulangan, uchlarida terminatorlar – shina.', 'mesh': 'Har bir kompyuter qolgan barchasi bilan bevosita ulangan – to\'liq bog\'langan topologiya.',
                           'tree': 'Kommutatorlar pog\'onama-pog\'ona ulangan – daraxt (ierarxik yulduz).'}[k]))
    out.append(dict(t='Y1', q='Rasmdagi tarmoqda markaziy qurilma (kommutator) ishdan chiqsa nima bo\'ladi?', svg=topo_svg('star'),
                    **dict(zip(['o', 'a'], opts4(rng, "butun tarmoq ishlamay qoladi", ["faqat bitta kompyuter uziladi", "tarmoq ishlashda davom etadi", "faqat Internet uziladi"]))),
                    e='Yulduz topologiyasida barcha aloqa markaziy qurilma orqali o\'tadi – u ishdan chiqsa, butun tarmoq to\'xtaydi.'))
    out.append(dict(t='Y1', q='Rasmdagi tarmoqda bitta kompyuterning kabeli uzilsa nima bo\'ladi?', svg=topo_svg('star'),
                    **dict(zip(['o', 'a'], opts4(rng, "faqat shu kompyuter tarmoqdan uziladi", ["butun tarmoq ishlamay qoladi", "tarmoq ikki qismga bo'linadi", "barcha kompyuterlar sekinlashadi, lekin ishlaydi"]))),
                    e='Yulduzda har bir kompyuter alohida kabelga ega, shuning uchun bitta kabel uzilishi faqat o\'sha kompyuterga ta\'sir qiladi.'))
    out.append(dict(t='Y1', q='Rasmdagi tarmoqda asosiy (umumiy) kabel bir joyda uzilsa nima bo\'ladi?', svg=topo_svg('bus'),
                    **dict(zip(['o', 'a'], opts4(rng, "butun tarmoq ishlamay qoladi", ["faqat bitta kompyuter uziladi", "tarmoq hech qanday ta'sirsiz ishlaydi", "faqat chetki kompyuterlar uziladi"]))),
                    e='Shina topologiyasida barcha kompyuterlar bitta magistralga bog\'liq – u uzilsa, signal aks etadi va butun tarmoq ishlamaydi.'))
    for n in (5, 6):
        k = n * (n - 1) // 2
        o, a = opts4(rng, str(k), [str(n * (n - 1)), str(n), str(k - 1), str(2 * n)])
        out.append(dict(t='Y1', q=f'Rasmdagi to\'liq bog\'langan tarmoqda {n} ta kompyuter bor. Nechta kabel kerak?', svg=topo_svg('mesh', n), o=o, a=a,
                        e=f'Har bir juftlik bitta kabel bilan ulanadi: n·(n−1)/2 = {n}·{n - 1}/2 = {k}.'))
    for x in out:
        x.update(sec='6. Tarmoqlar', top='Tarmoqlar va Internet', m="Tarmoq topologiyalari: 10–11-sinf, Cambridge (2023); 9-sinf darsliklari, kompyuter tarmoqlari")
    return out


# ================= 3. SmartArt turlari (o'zimiz chizgan soddalashtirilgan sxemalar) =================
C1, C2 = '#4c6ef5', '#748ffc'


def sa_svg(kind, small=False):
    b = []; W, H = 220, 130
    box = lambda x, y, w, h, c=C1: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{c}"/>'
    if kind == 'list':
        for i in range(3):
            b.append(box(20, 12 + i * 38, 180, 30, [C1, C2, '#91a7ff'][i]))
    elif kind == 'process':
        for i in range(3):
            b.append(box(8 + i * 72, 45, 52, 40))
            if i < 2:
                b.append(f'<path d="M{63 + i * 72} 57l14 8l-14 8z" fill="{C2}"/>')
    elif kind == 'cycle':
        for i in range(4):
            a = 2 * math.pi * i / 4 - math.pi / 2
            b.append(f'<circle cx="{110 + 45 * math.cos(a):.0f}" cy="{65 + 45 * math.sin(a):.0f}" r="18" fill="{C1}"/>')
            a2 = a + math.pi / 4
            b.append(f'<path d="M{110 + 45 * math.cos(a2) - 5:.0f} {65 + 45 * math.sin(a2) - 5:.0f}l10 5l-10 5z" fill="{C2}" transform="rotate({math.degrees(a2) + 90:.0f} {110 + 45 * math.cos(a2):.0f} {65 + 45 * math.sin(a2):.0f})"/>')
    elif kind == 'hier':
        b.append(box(85, 8, 50, 28)); b.append(f'<path d="M110 36V50M50 50H170M50 50V62M110 50V62M170 50V62" stroke="{INK}" fill="none"/>')
        for x in (25, 85, 145):
            b.append(box(x, 62, 50, 28, C2))
        b.append(f'<path d="M50 90V100M30 100H70M30 100V106M70 100V106" stroke="{INK}" fill="none"/>'); b += [box(15, 106, 30, 18, '#91a7ff'), box(55, 106, 30, 18, '#91a7ff')]
    elif kind == 'matrix':
        for i in range(2):
            for j in range(2):
                b.append(box(60 + j * 52, 14 + i * 52, 48, 48, [C1, C2][(i + j) % 2]))
    elif kind == 'pyramid':
        for i in range(3):
            y0 = 10 + i * 38; w0 = 30 + i * 60; w1 = w0 + 60
            b.append(f'<path d="M{110 - w0 / 2} {y0}h{w0}l30 36h-{w1}z" fill="{[C1, C2, "#91a7ff"][i]}" stroke="#fff"/>')
    elif kind == 'venn':
        b += [f'<circle cx="85" cy="65" r="45" fill="{C1}" fill-opacity="0.6"/>', f'<circle cx="135" cy="65" r="45" fill="{C2}" fill-opacity="0.6"/>']
    return svg(W, H, ''.join(b))


SA = {'list': "Ro'yxat (List)", 'process': 'Jarayon (Process)', 'cycle': 'Sikl (Cycle)', 'hier': 'Ierarxiya (Hierarchy)', 'matrix': 'Matritsa (Matrix)', 'pyramid': 'Piramida (Pyramid)', 'venn': "Munosabat (Relationship)"}
SAE = {'list': "bir-biriga bog'liq bo'lmagan yoki guruhlangan bandlarni ko'rsatadi", 'process': "bosqichlarni ketma-ketligi bilan ko'rsatadi", 'cycle': "takrorlanuvchi, aylana bo'ylab davom etadigan jarayonni ko'rsatadi",
       'hier': "bo'ysunish tuzilmasini (rahbar – xodimlar) ko'rsatadi", 'matrix': "butunning to'rt qismga bo'linishini (2×2) ko'rsatadi", 'pyramid': "proporsional yoki pog'onali munosabatlarni ko'rsatadi", 'venn': "to'plamlarning kesishishini (umumiy jihatlarni) ko'rsatadi"}


def smart_items(rng):
    out = []
    for k in SA:
        o, a = opts4(rng, SA[k], [v for kk, v in SA.items() if kk != k])
        out.append(dict(t='Y1', q="Word'da qo'yilgan SmartArt grafikasining sxematik ko'rinishi rasmda berilgan. U qaysi turga kiradi?", svg=sa_svg(k), o=o, a=a,
                        e=f'{SA[k]} turi {SAE[k]}.'))
    for task, k in [("Maktab ma'muriyati tuzilmasi: direktor, uning o'rinbosarlari va ularga bo'ysunuvchi bo'limlar", 'hier'),
                    ("Dasturni yaratish bosqichlari: masala → algoritm → kod → sinash", 'process'),
                    ("Suvning tabiatda aylanishi: bug'lanish → bulut → yomg'ir → daryo → yana bug'lanish", 'cycle')]:
        ks = [k] + rng.sample([x for x in SA if x != k], 3); rng.shuffle(ks)
        out.append(dict(t='Y1', q=f"Word hujjatida quyidagi ma'lumotni SmartArt bilan tasvirlash kerak: {task}. Qaysi turdagi SmartArt eng mos keladi?", o=['A', 'B', 'C', 'D'], a=ks.index(k),
                        os=[sa_svg(x) for x in ks], e=f'Mos tur – {SA[k]}: u {SAE[k]}.'))
    for x in out:
        x.update(sec='2. Kompyuter tizimlari va ofis', top='MS Word', m="Hujjatlarda shakl va blok-sxemalar yaratish: 6-sinf (2021), 12-dars, 63-bet; Word: SmartArt (Insert → SmartArt)")
    return out


# ================= 4. Qurilmalar (oddiy belgilar) =================
def dev(kind, x, y):
    s = ''
    if kind == 'monitor':
        s = f'<rect x="{x - 22}" y="{y - 18}" width="44" height="30" rx="2" fill="#e7f5ff" stroke="{INK}" stroke-width="2"/><path d="M{x} {y + 12}v6M{x - 10} {y + 19}h20" stroke="{INK}" stroke-width="2"/>'
    elif kind == 'klaviatura':
        s = f'<rect x="{x - 26}" y="{y - 10}" width="52" height="22" rx="3" fill="#f1f3f5" stroke="{INK}" stroke-width="2"/>' + ''.join(f'<rect x="{x - 22 + i * 9}" y="{y - 6 + j * 7}" width="6" height="5" fill="{INK}"/>' for i in range(5) for j in range(2)) + f'<rect x="{x - 13}" y="{y + 8 - 1}" width="26" height="3" fill="{INK}"/>'
    elif kind == 'sichqoncha':
        s = f'<rect x="{x - 11}" y="{y - 16}" width="22" height="32" rx="11" fill="#f1f3f5" stroke="{INK}" stroke-width="2"/><path d="M{x} {y - 16}v12M{x - 11} {y - 4}h22" stroke="{INK}"/>'
    elif kind == 'printer':
        s = f'<rect x="{x - 14}" y="{y - 18}" width="28" height="10" fill="#fff" stroke="{INK}" stroke-width="2"/><rect x="{x - 22}" y="{y - 8}" width="44" height="18" rx="3" fill="#dee2e6" stroke="{INK}" stroke-width="2"/><rect x="{x - 12}" y="{y + 6}" width="24" height="12" fill="#fff" stroke="{INK}" stroke-width="2"/>'
    elif kind == 'skaner':
        s = f'<rect x="{x - 24}" y="{y - 6}" width="48" height="16" rx="2" fill="#dee2e6" stroke="{INK}" stroke-width="2"/><path d="M{x - 24} {y - 6}l6 -10h36l6 10" fill="#e7f5ff" stroke="{INK}" stroke-width="2"/><path d="M{x - 18} {y + 2}h36" stroke="{ACC}" stroke-width="2"/>'
    elif kind == 'mikrofon':
        s = f'<rect x="{x - 7}" y="{y - 20}" width="14" height="22" rx="7" fill="#dee2e6" stroke="{INK}" stroke-width="2"/><path d="M{x - 12} {y - 4}a12 12 0 0 0 24 0M{x} {y + 8}v8M{x - 8} {y + 16}h16" fill="none" stroke="{INK}" stroke-width="2"/>'
    elif kind == 'karnay':
        s = f'<rect x="{x - 12}" y="{y - 20}" width="24" height="38" rx="3" fill="#dee2e6" stroke="{INK}" stroke-width="2"/><circle cx="{x}" cy="{y - 9}" r="5" fill="{INK}"/><circle cx="{x}" cy="{y + 7}" r="8" fill="{INK}"/>'
    elif kind == 'vebkamera':
        s = f'<circle cx="{x}" cy="{y - 4}" r="14" fill="#dee2e6" stroke="{INK}" stroke-width="2"/><circle cx="{x}" cy="{y - 4}" r="6" fill="{INK}"/><path d="M{x - 10} {y + 16}h20M{x} {y + 10}v6" stroke="{INK}" stroke-width="2"/>'
    elif kind == 'proyektor':
        s = f'<rect x="{x - 24}" y="{y - 10}" width="48" height="22" rx="4" fill="#dee2e6" stroke="{INK}" stroke-width="2"/><circle cx="{x + 12}" cy="{y + 1}" r="7" fill="#fff" stroke="{INK}" stroke-width="2"/><path d="M{x + 19} {y - 2}l14 -8M{x + 19} {y + 4}l14 8" stroke="{ACC}"/>'
    elif kind == 'naushnik':
        s = f'<path d="M{x - 16} {y + 6}v-6a16 16 0 0 1 32 0v6" fill="none" stroke="{INK}" stroke-width="3"/><rect x="{x - 20}" y="{y + 2}" width="9" height="16" rx="3" fill="{INK}"/><rect x="{x + 11}" y="{y + 2}" width="9" height="16" rx="3" fill="{INK}"/>'
    elif kind == 'flesh':
        s = f'<rect x="{x - 8}" y="{y - 8}" width="16" height="26" rx="3" fill="#4dabf7" stroke="{INK}" stroke-width="2"/><rect x="{x - 5}" y="{y - 17}" width="10" height="9" fill="#dee2e6" stroke="{INK}"/>'
    return s


IN = ['klaviatura', 'sichqoncha', 'skaner', 'mikrofon', 'vebkamera']
OUTD = ['monitor', 'printer', 'karnay', 'proyektor', 'naushnik']


def dev_items(rng, n):
    out = []
    while len(out) < n:
        ks = rng.sample(IN, 3) + rng.sample(OUTD, 3); rng.shuffle(ks)
        want = 'kiritish' if len(out) % 2 == 0 else 'chiqarish'
        grp = IN if want == 'kiritish' else OUTD
        right = ', '.join(str(i + 1) for i, k in enumerate(ks) if k in grp)
        other = ', '.join(str(i + 1) for i, k in enumerate(ks) if k not in grp)
        idx = list(range(1, 7))
        wr = [other] + [', '.join(map(str, sorted(rng.sample(idx, 3)))) for _ in range(6)]
        try:
            o, a = opts4(rng, right, wr)
        except AssertionError:
            continue
        b = ''.join(dev(k, 45 + (i % 3) * 90, 34 + (i // 3) * 84) + T(45 + (i % 3) * 90 - 34, 34 + (i // 3) * 84 - 18, str(i + 1), 13, bold=True, fill=ACC)
                    + T(45 + (i % 3) * 90, 34 + (i // 3) * 84 + 34, k.replace('vebkamera', 'veb-kamera'), 10, 'middle', '#495057') for i, k in enumerate(ks))
        out.append(dict(t='Y1', q=f'Rasmdagi qurilmalardan qaysilari {want} qurilmalari? (raqamlarini tanlang)', svg=svg(270, 176, b), o=o, a=a,
                        e='Rasmdagi qurilmalar: ' + ', '.join(f'{i + 1} – {k}' for i, k in enumerate(ks)) + f'. Kiritish qurilmalari ma\'lumotni kompyuterga kiritadi (klaviatura, sichqoncha, skaner, mikrofon, veb-kamera); chiqarish qurilmalari natijani foydalanuvchiga beradi (monitor, printer, karnay, proyektor, naushnik).'))
    for x in out:
        x.update(sec='2. Kompyuter tizimlari va ofis', top="Apparat va dasturiy ta'minot, OT", m="Kompyuter qurilmalari: kiritish va chiqarish qurilmalari — 5-sinf (2020), 7-sinf darsliklari")
    return out


# ================= 5. Word formatlash va PowerPoint maketlari =================
LOREM = ['Informatika fanini', "o'rganish bugungi", 'kunda har bir', "o'quvchi uchun", 'muhim ahamiyatga ega.']


def para_svg(align):
    W = 220; b = [f'<rect x="1" y="1" width="{W - 2}" height="92" fill="#fff" stroke="{GR}"/>']
    widths = [180, 150, 190, 120, 160] if align != 'justify' else [200, 200, 200, 200, 110]
    for i, w in enumerate(widths):
        x = {'left': 10, 'center': (W - w) / 2, 'right': W - 10 - w, 'justify': 10}[align]
        b.append(f'<rect x="{x:.0f}" y="{10 + i * 16}" width="{w}" height="7" rx="2" fill="#adb5bd"/>')
    return svg(W, 94, ''.join(b))


AL = {'left': "Chap tomonga tekislash (Align Left, Ctrl+L)", 'center': "Markazga tekislash (Center, Ctrl+E)", 'right': "O'ng tomonga tekislash (Align Right, Ctrl+R)", 'justify': "Kenglik bo'yicha tekislash (Justify, Ctrl+J)"}


def fx_svg(kind):
    W = 220; b = [f'<rect x="1" y="1" width="{W - 2}" height="58" fill="#fff" stroke="{GR}"/>']
    if kind == 'sup':
        b.append(f'<text x="70" y="38" font-size="22" fill="{INK}">x<tspan dy="-10" font-size="14">2</tspan><tspan dy="10"> + y</tspan><tspan dy="-10" font-size="14">3</tspan></text>')
    elif kind == 'sub':
        b.append(f'<text x="80" y="36" font-size="22" fill="{INK}">H<tspan dy="7" font-size="14">2</tspan><tspan dy="-7">O</tspan></text>')
    elif kind == 'strike':
        b.append(f'<text x="40" y="38" font-size="20" fill="{INK}" text-decoration="line-through">eski narx</text><path d="M40 31H128" stroke="{INK}" stroke-width="1.5"/><text x="136" y="38" font-size="20" fill="{INK}">yangi</text>')
    elif kind == 'drop':
        b.append(f'<text x="10" y="50" font-size="44" font-weight="bold" fill="{C1}">I</text>')
        b += [f'<rect x="{38 if i < 2 else 10}" y="{12 + i * 14}" width="{170 if i < 2 else 198}" height="7" rx="2" fill="#adb5bd"/>' for i in range(3)]
    elif kind == 'cols':
        for c in range(2):
            b += [f'<rect x="{10 + c * 106}" y="{10 + i * 12}" width="94" height="6" rx="2" fill="#adb5bd"/>' for i in range(4)]
    return svg(W, 60, ''.join(b))


FX = {'sup': "Yuqori indeks (Superscript)", 'sub': "Quyi indeks (Subscript)", 'strike': "Ustidan chizish (Strikethrough)", 'drop': "Bosh harf (Drop Cap)", 'cols': "Ustunlar (Columns) – 2 ta ustun"}


def slide_svg(kind):
    W, H = 160, 100; b = [f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" fill="#fff" stroke="{INK}" stroke-width="1.5"/>']
    ph = lambda x, y, w, h, t: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#868e96" stroke-dasharray="4 3"/>' + T(x + w / 2, y + h / 2 + 4, t, 9, 'middle', '#868e96')
    if kind == 'title':
        b += [ph(15, 25, 130, 28, 'Sarlavha'), ph(30, 60, 100, 16, 'Kichik sarlavha')]
    elif kind == 'tc':
        b += [ph(10, 8, 140, 18, 'Sarlavha'), ph(10, 32, 140, 60, 'Matn / obyekt')]
    elif kind == 'two':
        b += [ph(10, 8, 140, 18, 'Sarlavha'), ph(10, 32, 66, 60, 'Obyekt'), ph(84, 32, 66, 60, 'Obyekt')]
    elif kind == 'only':
        b += [ph(10, 8, 140, 18, 'Sarlavha')]
    elif kind == 'blank':
        pass
    return svg(W, H, ''.join(b))


SL = {'title': "Sarlavhali slayd (Title Slide)", 'tc': "Sarlavha va obyekt (Title and Content)", 'two': "Ikki obyekt (Two Content)", 'only': "Faqat sarlavha (Title Only)", 'blank': "Bo'sh slayd (Blank)"}


def office_items(rng):
    out = []
    for k in AL:
        o, a = opts4(rng, AL[k], [v for kk, v in AL.items() if kk != k])
        out.append(dict(t='Y1', top='MS Word', q="Rasmda Word hujjatidagi xatboshi (abzas) sxematik ko'rsatilgan: kulrang chiziqlar – matn qatorlari. Xatboshiga qanday tekislash qo'llangan?", svg=para_svg(k), o=o, a=a,
                        e={'left': "Qatorlar chap chekkadan boshlanadi, o'ng cheti notekis.", 'center': "Har bir qator o'rtada, ikki cheti ham notekis.", 'right': "Qatorlar o'ng chekkaga tekislangan, chap cheti notekis.",
                           'justify': "Oxirgisidan boshqa barcha qatorlar ikkala chekkaga yetadi – kenglik bo'yicha tekislash."}[k]))
    for k in FX:
        o, a = opts4(rng, FX[k], [v for kk, v in FX.items() if kk != k])
        out.append(dict(t='Y1', top='MS Word', q="Rasmdagi natijani olish uchun Word'da qaysi formatlash imkoniyatidan foydalanilgan?", svg=fx_svg(k), o=o, a=a,
                        e={'sup': "Daraja ko'rsatkichi satrdan yuqorida kichik yoziladi – yuqori indeks (Ctrl+Shift+=).", 'sub': "Kimyoviy formuladagi 2 satrdan pastda – quyi indeks (Ctrl+=).",
                           'strike': "Matn o'rtasidan chiziq o'tgan – ustidan chizish.", 'drop': "Xatboshining birinchi harfi bir necha qator balandlikda – bosh harf (Insert → Drop Cap).",
                           'cols': "Matn gazetadagidek ikki ustunga bo'lingan (Layout → Columns)."}[k]))
    for k in SL:
        o, a = opts4(rng, SL[k], [v for kk, v in SL.items() if kk != k])
        out.append(dict(t='Y1', top='MS PowerPoint', q="Rasmda PowerPoint slaydining maketi (to'ldiriladigan joylar) ko'rsatilgan. Bu qaysi maket (Layout)?", svg=slide_svg(k), o=o, a=a,
                        e=f'Maket slayddagi to\'ldiriladigan joylar (placeholder) joylashuvini belgilaydi. Rasmdagi – {SL[k]}.'))
    for x in out:
        x.update(sec='2. Kompyuter tizimlari va ofis', m="Matn muharriri va taqdimotlar: 5–6-sinf darsliklari (Word: 17-dars, 62-bet; PowerPoint: 6-sinf, 29-dars, 139-bet)")
    return out


# ================= 6. Access: obyektlar va bog'lanishlar =================
def tbl_box(x, y, name, fields, key=None):
    h = 20 + 18 * len(fields)
    s = f'<rect x="{x}" y="{y}" width="120" height="{h}" fill="#fff" stroke="{INK}"/><rect x="{x}" y="{y}" width="120" height="20" fill="#dbe4ff" stroke="{INK}"/>' + T(x + 6, y + 14, name, 12, bold=True)
    for i, f in enumerate(fields):
        if f == key:
            s += f'<path d="M{x + 8} {y + 31 + i * 18}a3 3 0 1 1 0.1 0M{x + 11} {y + 31 + i * 18}h7v3" fill="none" stroke="{ACC}" stroke-width="1.5"/>'
        s += T(x + 24, y + 35 + i * 18, f, 11)
    return s, h


def rel_svg(one_side='left'):
    a, ha = tbl_box(10, 10, "Sinflar", ['SinfID', 'Nomi', 'Rahbar'], 'SinfID')
    b, hb = tbl_box(210, 10, "O'quvchilar", ['OquvchiID', 'Familiya', 'Ism', 'SinfID'], 'OquvchiID')
    line = f'<path d="M130 {10 + 31}H170V{10 + 31 + 3 * 18}H210" fill="none" stroke="{INK}" stroke-width="1.5"/>' + T(136, 38, '1', 12, bold=True, fill=ACC) + T(196, 10 + 31 + 3 * 18 - 3, '∞', 14, bold=True, fill=ACC)
    return svg(340, 110, a + b + line)


def obj_svg(kind):
    W, H = 220, 130; b = [f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" fill="#fff" stroke="{GR}"/>']
    if kind == 'table':
        for r in range(5):
            for c in range(3):
                b.append(f'<rect x="{10 + c * 66}" y="{10 + r * 22}" width="66" height="22" fill="{"#e9ecef" if r == 0 else "#fff"}" stroke="{GR}"/>')
        b += [T(14, 25, 'Familiya', 10, bold=True), T(80, 25, 'Ism', 10, bold=True), T(146, 25, 'Sinf', 10, bold=True)]
    elif kind == 'form':
        b.append(T(12, 22, "O'quvchi ma'lumotlari", 12, bold=True))
        for i, f in enumerate(['Familiya', 'Ism', 'Sinf']):
            b += [T(14, 48 + i * 24, f + ':', 10), f'<rect x="70" y="{36 + i * 24}" width="120" height="17" fill="#fff" stroke="{INK}"/>']
        b += [f'<rect x="14" y="108" width="20" height="14" fill="#e9ecef" stroke="{INK}"/>', T(19, 119, '◀', 9), f'<rect x="38" y="108" width="20" height="14" fill="#e9ecef" stroke="{INK}"/>', T(43, 119, '▶', 9)]
    elif kind == 'report':
        b += [T(110, 22, "Sinflar bo'yicha hisobot", 12, 'middle', bold=True), f'<path d="M10 30H210" stroke="{INK}"/>']
        b += [f'<rect x="16" y="{38 + i * 14}" width="{150 - i * 20}" height="6" fill="#adb5bd"/>' for i in range(4)]
        b += [f'<path d="M10 100H210" stroke="{INK}"/>', T(16, 116, 'Jami: 124', 11, bold=True), T(204, 124, '1-bet', 9, 'end', '#868e96')]
    elif kind == 'query':
        b.append(f'<rect x="10" y="8" width="70" height="44" fill="#fff" stroke="{INK}"/><rect x="10" y="8" width="70" height="12" fill="#dbe4ff"/>')
        b += [T(14, 32, 'Familiya', 8), T(14, 44, 'Ball', 8)]
        lab = ['Maydon:', 'Saralash:', 'Shart:']
        for i, l in enumerate(lab):
            b += [T(12, 72 + i * 18, l, 9, bold=True)] + [f'<rect x="{62 + c * 74}" y="{60 + i * 18}" width="74" height="18" fill="#fff" stroke="{GR}"/>' for c in range(2)]
        b += [T(66, 73, 'Familiya', 9), T(140, 73, 'Ball', 9), T(140, 109, '>=80', 9)]
    return svg(W, H, ''.join(b))


AO = {'table': 'Jadval (Table)', 'form': 'Forma (Form)', 'report': 'Hisobot (Report)', 'query': "So'rov (Query) konstruktori"}


def access_items(rng):
    out = []
    for k in AO:
        o, a = opts4(rng, AO[k], [v for kk, v in AO.items() if kk != k] + ['Makros (Macro)'])
        out.append(dict(t='Y1', q="Rasmda MS Access obyektining sxematik ko'rinishi berilgan. Bu qaysi obyekt?", svg=obj_svg(k), o=o, a=a,
                        e={'table': "Satr va ustunlardan iborat to'r – ma'lumotlar saqlanadigan jadval.", 'form': "Maydonlar va yozuvlar bo'ylab yurish tugmalari – ma'lumot kiritish uchun forma.",
                           'report': "Sarlavha, guruhlar, yakuniy son va bet raqami – chop etishga tayyor hisobot.", 'query': "Jadval maydonlari va «Maydon / Saralash / Shart» qatorlari – so'rov konstruktori."}[k]))
    qs = [("Rasmdagi ikki jadval o'rtasida qanday bog'lanish o'rnatilgan?", "birga-ko'p (1:∞)", ["birga-bir (1:1)", "ko'pga-ko'p (∞:∞)", "bog'lanish yo'q"],
           "«1» tomonidagi bitta sinfga «∞» tomonidagi ko'p o'quvchi mos keladi – birga-ko'p bog'lanish."),
          ("Rasmda «O'quvchilar» jadvalidagi SinfID maydoni qanday vazifani bajaradi?", "tashqi kalit (boshqa jadvalning birlamchi kalitiga ishora qiladi)",
           ["birlamchi kalit", "hisoblanadigan maydon", "indekslanmagan matn maydoni"], "SinfID «Sinflar» jadvalida birlamchi kalit, «O'quvchilar» da esa bog'lash uchun ishlatiladigan tashqi kalit."),
          ("Rasmda «Sinflar» jadvalining birlamchi kaliti (kalit belgisi bilan) qaysi maydon?", 'SinfID', ['Nomi', 'Rahbar', 'OquvchiID'],
           "Kalit belgisi qo'yilgan maydon – birlamchi kalit; u har bir yozuvni yagona aniqlaydi."),
          ("Rasmdagi bog'lanishda «ma'lumotlar yaxlitligi» yoqilgan bo'lsa, nima mumkin bo'lmaydi?", "«Sinflar» jadvalida yo'q SinfID bilan o'quvchi qo'shish",
           ["yangi sinf qo'shish", "o'quvchi familiyasini o'zgartirish", "bitta sinfga ko'p o'quvchi qo'shish"],
           "Yaxlitlik tashqi kalit faqat mavjud birlamchi kalit qiymatiga ishora qilishini kafolatlaydi.")]
    for q, r, w, e in qs:
        o, a = opts4(rng, r, w)
        out.append(dict(t='Y1', q=q, svg=rel_svg(), o=o, a=a, e=e))
    for x in out:
        x.update(sec="4. Dasturlash va ma'lumotlar", top="Ma'lumotlar bazasi (Access, SQL)", m="Ma'lumotlar bazasini yaratish, forma va hisobot: 11-sinf, 3–8-darslar, 15–53-betlar; jadvallarni bog'lash: 5-dars, 30-bet")
    return out


# ================= 7. HTML forma elementlari =================
def ctl_svg(kind):
    W, H = 220, 46; b = []
    if kind == 'text':
        b = [f'<rect x="10" y="12" width="160" height="22" fill="#fff" stroke="#868e96"/>', T(16, 28, 'Aliyev', 12)]
    elif kind == 'password':
        b = [f'<rect x="10" y="12" width="160" height="22" fill="#fff" stroke="#868e96"/>', T(16, 29, '••••••', 14)]
    elif kind == 'radio':
        b = [f'<circle cx="18" cy="23" r="6" fill="#fff" stroke="#495057"/><circle cx="18" cy="23" r="3" fill="{C1}"/>', T(28, 27, "O'g'il", 12), f'<circle cx="90" cy="23" r="6" fill="#fff" stroke="#495057"/>', T(100, 27, 'Qiz', 12)]
    elif kind == 'checkbox':
        b = [f'<rect x="12" y="16" width="13" height="13" rx="2" fill="{C1}"/><path d="M15 23l3 3l5 -6" stroke="#fff" stroke-width="2" fill="none"/>', T(32, 27, 'Python', 12),
             f'<rect x="100" y="16" width="13" height="13" rx="2" fill="#fff" stroke="#495057"/>', T(120, 27, 'Scratch', 12)]
    elif kind == 'select':
        b = [f'<rect x="10" y="12" width="140" height="22" rx="3" fill="#fff" stroke="#868e96"/>', T(16, 28, '9-sinf', 12), f'<path d="M134 20l5 6l5 -6" fill="none" stroke="{INK}" stroke-width="1.5"/>']
    elif kind == 'textarea':
        H = 70; b = [f'<rect x="10" y="8" width="190" height="54" fill="#fff" stroke="#868e96"/>', T(16, 24, 'Fikringizni yozing...', 11, fill='#868e96'), f'<path d="M192 56l6 -6M195 58l3 -3" stroke="#868e96"/>']
    elif kind == 'submit':
        b = [f'<rect x="10" y="10" width="90" height="26" rx="4" fill="#e9ecef" stroke="#868e96"/>', T(55, 27, 'Yuborish', 12, 'middle')]
    return svg(W, H, ''.join(b))


CT = {'text': '<input type="text">', 'password': '<input type="password">', 'radio': '<input type="radio">', 'checkbox': '<input type="checkbox">',
      'select': '<select> … <option>', 'textarea': '<textarea>', 'submit': '<input type="submit">'}
CTE = {'text': "bir qatorli oddiy matn maydoni", 'password': "kiritilgan belgilar nuqta bilan yashiriladigan parol maydoni", 'radio': "bir guruhdan faqat bittasini tanlash (radio tugma)",
       'checkbox': "bir nechtasini tanlash mumkin bo'lgan belgilash katakchalari", 'select': "ochiladigan ro'yxat", 'textarea': "ko'p qatorli matn maydoni", 'submit': "formani serverga yuboruvchi tugma"}


def form_items(rng):
    out = []
    for k in CT:
        o, a = opts4(rng, CT[k], [v for kk, v in CT.items() if kk != k])
        out.append(dict(t='Y1', q="Rasmdagi forma elementi qaysi HTML kodi bilan hosil qilinadi?", svg=ctl_svg(k), o=o, a=a, e=f'Rasmda {CTE[k]} – {CT[k]}.'))
    for k in ['radio', 'checkbox', 'password']:
        ks = [k] + rng.sample([x for x in CT if x != k], 3); rng.shuffle(ks)
        code = {'radio': '<input type="radio" name="jins"> O\'g\'il\n<input type="radio" name="jins"> Qiz', 'checkbox': '<input type="checkbox"> Python\n<input type="checkbox"> Scratch',
                'password': '<input type="password">'}[k]
        out.append(dict(t='Y1', pre=True, q='Quyidagi kod brauzerda qanday ko\'rinadi?\n' + code, o=['A', 'B', 'C', 'D'], a=ks.index(k), os=[ctl_svg(x) for x in ks], e=f'Bu kod {CTE[k]} hosil qiladi.'))
    for x in out:
        x.update(sec='5. Grafika va veb', top='HTML / CSS', m="Veb-sahifaga formalar joylashtirish: 7-sinf (2021), 31-dars, 135-bet")
    return out


# ================= 8. Grafik muharrir asboblari (o'zimiz chizgan umumiy belgilar) =================
def tool_svg(kind):
    b = [f'<rect x="1" y="1" width="58" height="58" rx="8" fill="#f8f9fa" stroke="{GR}"/>']
    if kind == 'pencil':
        b.append(f'<path d="M16 44l4 -10l18 -18l6 6l-18 18z" fill="#ffd43b" stroke="{INK}" stroke-width="1.5"/><path d="M16 44l4 -10l6 6z" fill="{INK}"/>')
    elif kind == 'brush':
        b.append(f'<path d="M40 12l8 8l-14 14l-8 -8z" fill="#868e96" stroke="{INK}"/><path d="M26 26l8 8c-2 8 -10 12 -20 12c4 -4 2 -12 12 -20z" fill="{ACC}" stroke="{INK}"/>')
    elif kind == 'eraser':
        b.append(f'<path d="M14 36l18 -18l14 14l-18 18h-8z" fill="#ffc9c9" stroke="{INK}" stroke-width="1.5"/><path d="M22 28l14 14" stroke="{INK}"/><path d="M12 50h36" stroke="{INK}"/>')
    elif kind == 'fill':
        b.append(f'<path d="M14 28l14 -14l14 14l-14 14z" fill="#fff" stroke="{INK}" stroke-width="1.5"/><path d="M14 28h28l-14 14z" fill="#4dabf7"/><path d="M46 34c3 5 4 8 0 9c-4 -1 -3 -4 0 -9z" fill="#4dabf7" stroke="{INK}"/>')
    elif kind == 'picker':
        b.append(f'<path d="M14 46l18 -18l4 4l-18 18h-4z" fill="#fff" stroke="{INK}" stroke-width="1.5"/><path d="M34 22l6 -6a4 4 0 0 1 6 6l-6 6z" fill="{INK}"/>')
    elif kind == 'zoom':
        b.append(f'<circle cx="26" cy="26" r="12" fill="#e7f5ff" stroke="{INK}" stroke-width="2.5"/><path d="M35 35l12 12" stroke="{INK}" stroke-width="4" stroke-linecap="round"/><path d="M20 26h12M26 20v12" stroke="{INK}" stroke-width="2"/>')
    elif kind == 'text':
        b.append(T(30, 44, 'A', 34, 'middle', INK, True))
    elif kind == 'select':
        b.append(f'<rect x="12" y="14" width="34" height="30" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="4 3"/>')
    elif kind == 'line':
        b.append(f'<path d="M12 46L48 14" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>')
    elif kind == 'rect':
        b.append(f'<rect x="12" y="16" width="36" height="26" fill="none" stroke="{INK}" stroke-width="3"/>')
    return svg(60, 60, ''.join(b))


TL = {'pencil': "Qalam – ingichka, qattiq qirrali chiziq chizish", 'brush': "Mo'yqalam (cho'tka) – yumshoq, qalinligi sozlanadigan chiziq chizish", 'eraser': "O'chirg'ich – tasvir qismini o'chirish",
      'fill': "Bo'yoq chelagi (to'ldirish) – yopiq sohani rang bilan to'ldirish", 'picker': "Pipetka – tasvirdagi rangni namunadan olish", 'zoom': "Lupa (masshtab) – tasvirni kattalashtirib/kichraytirib ko'rish",
      'text': "Matn – tasvirga yozuv qo'shish", 'select': "To'rtburchak ajratish – tasvirning bir qismini tanlash", 'line': "To'g'ri chiziq chizish", 'rect': "To'rtburchak shaklini chizish"}


def tool_items(rng):
    out = []
    keys = list(TL)
    for k in keys:
        o, a = opts4(rng, TL[k], rng.sample([v for kk, v in TL.items() if kk != k], 5))
        out.append(dict(t='Y1', q="Grafik muharrir (Paint, Photoshop, GIMP) asboblar panelidagi rasmdagi belgi odatda qaysi asbobni bildiradi?", svg=tool_svg(k), o=o, a=a, e=TL[k] + '.'))
    for x in out:
        x.update(sec='5. Grafika va veb', top='Grafika (Photoshop, Paint, Corel...)', m="Paint (5-sinf, 2020, 68–85-betlar) va Photoshop (7-sinf, 2021, 50–73-betlar) asboblari; belgilar soddalashtirib chizilgan")
    return out


def items(seed=44):
    rng = random.Random(seed)
    res = tree_items(rng, 10) + topo_items(rng) + smart_items(rng) + dev_items(rng, 8) + office_items(rng) + access_items(rng) + form_items(rng) + tool_items(rng)
    for r in res:
        r.setdefault('lvl', "Qo'llash")
    return res


if __name__ == '__main__':
    its = items(); import collections
    print(len(its), collections.Counter(i['top'] for i in its))
