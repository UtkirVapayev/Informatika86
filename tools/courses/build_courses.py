"""Kurslar: modullar, darslar rejasi va tayyor darslar (taqdimot slaydlari) -> web/courses.json.
Dars matnlari Claude tomonidan yangidan yozilgan (darsliklardan ko'chirilmagan), darsliklar faqat bet bilan havola qilinadi.
Hisob-kitoblar shu skriptda tekshiriladi (assert)."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../visual'))
from vis import svg, INK, ACC
from gen_excel import table_svg

OUT = os.path.join(os.path.dirname(__file__), '../../web/courses.json')
BLUE, GREEN, RED, GREY = '#1d5bd8', '#0a8a5c', '#d1343b', '#868e96'


def T(x, y, s, size=14, anchor='middle', fill=INK, bold=False):
    s = str(s).replace('&', '&amp;').replace('<', '&lt;')
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{" font-weight=\"bold\"" if bold else ""}>{s}</text>'


MODULES = [
    ('m1', '1. Axborot va raqamli savodxonlik', 'Axborot', '💡', '#0b8fae', 3,
     ["Axborot va uning xossalari", "O'lchov birliklari", "Kodlash: ASCII va Unicode", "Grafik va tovush hajmi", "Uzatish tezligi", "Raqamli madaniyat va mualliflik huquqi"]),
    ('m2', '2. Kompyuter tizimlari va ofis', 'Kompyuter va ofis', '🖥️', '#1d5bd8', 7,
     ["Qurilmalar va arxitektura", "OT, fayl yo'li, qidiruv shablonlari", "Tezkor tugmalar", "Word: formatlash va jadval", "Word: SmartArt va obyektlar",
      "Excel: manzillar va formulalar", "Excel: funksiyalar", "Excel: diagramma, filtr, saralash", "PowerPoint"]),
    ('m3', '3. Mantiq va algoritmlar', 'Mantiq va algoritmlar', '🧠', '#7048e8', 8,
     ["Sanoq sistemalari: o'tkazish", "Sanoq sistemalarida amallar", "Mantiqiy amallar va rostlik jadvali", "Mantiqiy sxemalar", "Mantiqiy masalalar",
      "Algoritm xossalari va turlari", "Blok-sxema va psevdokod", "Ijrochilar: Robot va LOGO",
      "Standart algoritmlar va murakkablik", "Kombinatorika"]),
    ('m4', "4. Dasturlash va ma'lumotlar", "Dasturlash va ma'lumotlar", '🐍', '#2b8a3e', 8,
     ["Python: tiplar va operatorlar", "Python: shart va sikllar", "Python: satrlar", "Python: ro'yxat va lug'at", "Python: funksiyalar", "JavaScript asoslari",
      "Scratch", "MBBT va Access", "SQL"]),
    ('m5', '5. Grafika va veb', 'Grafika va veb', '🎨', '#e8590c', 5,
     ["Rastr, vektor, formatlar va ranglar", "Grafik muharrirlar", "HTML asoslari", "HTML jadval va forma", "CSS", "Veb-sayt: JavaScript, hosting, CMS"]),
    ('m6', '6. Tarmoqlar', 'Tarmoqlar', '🌐', '#1098ad', 2,
     ["Tarmoq turlari, topologiya va uskunalar", "IP-manzil va niqob", "URL, DNS, protokollar, e-pochta"]),
    ('m7', '7. Xavfsizlik va raqamli xizmatlar', 'Xavfsizlik', '🛡️', '#c2255c', 2,
     ["Zararli dasturlar va himoya", "Fishing, parol, shifrlash", "E-hukumat, bulut, SMM/CMS/LMS"]),
    ('m8', '9. Kasb standarti', 'Kasb standarti', '📋', '#5c940d', 5,
     ["Kasb standarti: 1–2-sohalar", "Kasb standarti: 3–4-sohalar", "Kasb standarti: 5–6-sohalar", "Kasb standarti: 7-soha va takrorlash"]),
    ('m9', '10. Pedagogik mahorat', 'Pedagogik mahorat', '🎓', '#d6336c', 10,
     ["Didaktik tamoyillar", "Ta'lim metodlari va interfaol usullar", "Ta'lim texnologiyalari", "Blum taksonomiyasi va baholash", "Dars turlari va shakllari",
      "Informatika o'qitish metodikasi", "Nutq texnikasi va refleksiya", "Pedagogik qobiliyat va boshqaruv uslubi"]),
]
FREE_FIRST = True   # har modulning birinchi darsi bepul


# ============ SVG yordamchilar ============
def digits_table():
    rows = [('2 lik', '0 1', 'ikkilik'), ('8 lik', '0 1 2 3 4 5 6 7', 'sakkizlik'), ('10 lik', '0 1 2 … 9', "o'nlik"), ('16 lik', '0 … 9  A B C D E F', "o'n oltilik")]
    b = []; y = 10
    for i, (n, d, w) in enumerate(rows):
        b.append(f'<rect x="10" y="{y}" width="320" height="40" rx="10" fill="{["#e7f5ff", "#f3f0ff", "#f8f9fa", "#fff4e6"][i]}" stroke="#dee2e6"/>')
        b.append(T(56, y + 26, n, 16, bold=True, fill=[BLUE, '#7048e8', INK, '#e8590c'][i]))
        b.append(T(110, y + 26, d, 15, 'start', fill=INK))
        y += 48
    b.append(T(170, y + 14, 'A=10  B=11  C=12  D=13  E=14  F=15', 14, fill='#e8590c', bold=True))
    return svg(340, y + 24, ''.join(b))


def places_svg(bits):
    n = len(bits); W = 50 * n + 20; b = []
    for i, c in enumerate(bits):
        x = 10 + i * 50; p = 2 ** (n - 1 - i); on = c == '1'
        b.append(f'<rect x="{x}" y="10" width="44" height="44" rx="8" fill="{"#e7f5ff" if on else "#f8f9fa"}" stroke="{BLUE if on else "#dee2e6"}" stroke-width="2"/>')
        b.append(T(x + 22, 40, c, 22, bold=True, fill=BLUE if on else GREY))
        b.append(T(x + 22, 74, str(p), 14, fill=INK if on else '#adb5bd', bold=on))
        b.append(T(x + 22, 92, f'2^{n - 1 - i}', 11, fill=GREY))
    tot = sum(2 ** (n - 1 - i) for i, c in enumerate(bits) if c == '1')
    b.append(T(W / 2, 122, ' + '.join(str(2 ** (n - 1 - i)) for i, c in enumerate(bits) if c == '1') + f' = {tot}', 16, bold=True, fill=GREEN))
    return svg(W, 134, ''.join(b))


def group_svg(bits, k, base):
    pad = (-len(bits)) % k; b2 = '0' * pad + bits; groups = [b2[i:i + k] for i in range(0, len(b2), k)]
    gw = k * 22 + 16; W = len(groups) * (gw + 10) + 20; b = []
    for i, g in enumerate(groups):
        x = 10 + i * (gw + 10); v = int(g, 2); d = '0123456789ABCDEF'[v]
        b.append(f'<rect x="{x}" y="10" width="{gw}" height="40" rx="8" fill="#fff4e6" stroke="#e8590c" stroke-width="2"/>')
        b.append(T(x + gw / 2, 37, g, 18, fill=INK, bold=True))
        b.append(f'<path d="M{x + gw / 2} 54v16" stroke="#e8590c" stroke-width="2"/>')
        b.append(f'<circle cx="{x + gw / 2}" cy="88" r="17" fill="#e8590c"/>' + T(x + gw / 2, 95, d, 18, fill='#fff', bold=True))
    return svg(W, 116, ''.join(b))


def pyramid_svg():
    lv = [('Yaratish', '#d6336c'), ('Baholash', '#e8590c'), ('Tahlil qilish', '#f59f00'), ("Qo'llash", '#2b8a3e'), ('Tushunish', '#1098ad'), ('Eslab qolish', '#1d5bd8')]
    b = []; H = 42; W = 340
    for i, (n, c) in enumerate(lv):
        y = 10 + i * H; w0 = 60 + i * 50; w1 = w0 + 50
        b.append(f'<path d="M{W / 2 - w0 / 2} {y}h{w0}l25 {H - 4}h-{w1}z" fill="{c}"/>')
        b.append(T(W / 2, y + 25, n, 14, fill='#fff', bold=True))
    b.append(T(W - 4, 24, 'yuqori', 11, 'end', GREY)); b.append(T(W - 4, 10 + 6 * H - 6, 'quyi', 11, 'end', GREY))
    return svg(W, 10 + 6 * H + 6, ''.join(b))


def assess_svg():
    b = [f'<path d="M20 60H330" stroke="{INK}" stroke-width="2" marker-end="url(#ar)"/>',
         f'<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>']
    for x, n, s, c in [(40, 'Diagnostik', 'boshida', '#1098ad'), (175, 'Formativ', 'jarayonda', '#2b8a3e'), (305, 'Summativ', 'yakunda', '#d6336c')]:
        b.append(f'<circle cx="{x}" cy="60" r="9" fill="{c}"/>' + T(x, 38, n, 14, fill=c, bold=True) + T(x, 90, s, 13, fill=INK))
    b.append(f'<path d="M95 60h150" stroke="#2b8a3e" stroke-width="6" stroke-opacity=".25"/>')
    b.append(T(175, 112, "qayta aloqa → o'qitishni moslashtirish", 12, fill=GREY))
    return svg(345, 122, ''.join(b))


def if_svg():
    b = [f'<defs><marker id="ia" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>',
         f'<path d="M170 10l90 30l-90 30l-90 -30z" fill="#fff4e6" stroke="#e8590c" stroke-width="2"/>', T(170, 45, 'B2 >= 60 ?', 15, bold=True),
         f'<path d="M80 40H40V95" fill="none" stroke="{INK}" stroke-width="1.6" marker-end="url(#ia)"/>', f'<path d="M260 40H300V95" fill="none" stroke="{INK}" stroke-width="1.6" marker-end="url(#ia)"/>',
         T(60, 32, 'rost', 12, fill=GREEN, bold=True), T(282, 32, "yolg'on", 12, fill=RED, bold=True),
         f'<rect x="0" y="98" width="90" height="34" rx="8" fill="#ebfbee" stroke="{GREEN}"/>', T(45, 120, '"o\'tdi"', 14, fill=GREEN, bold=True),
         f'<rect x="250" y="98" width="100" height="34" rx="8" fill="#fff5f5" stroke="{RED}"/>', T(300, 120, '"o\'tmadi"', 14, fill=RED, bold=True)]
    return svg(352, 140, ''.join(b))


# ============ Darslar ============
L = {}

# ---------- 1. Sanoq sistemalari ----------
def tobase(n, b):
    s = ''
    while n:
        s = '0123456789ABCDEF'[n % b] + s; n //= b
    return s or '0'


steps45 = []
n = 45
while n:
    steps45.append({'p': f'{n} : 2 = {n // 2},  qoldiq **{n % 2}**'}); n //= 2
assert tobase(45, 2) == '101101' and tobase(13, 2) == '1101' and int('11010110', 2) == 0xD6
assert int('1100100', 2) == 100 and int('145', 8) == 101 and 0x63 == 99

L['m3-1'] = dict(
    title="Sanoq sistemalari: o'tkazish", min=12, exam='1–2 ta savol', sec='3. Mantiq va algoritmlar',
    match=r"sanoq sistema|₂|₈|₁₆|ikkilik|sakkizlik|o.n oltilik", goal="Sonni 2, 8, 10 va 16 lik sanoq sistemalari orasida tez va xatosiz o'tkazish.",
    book=["7-sinf (Fayziyeva va b., 2021), 2–3-darslar, 9–16-betlar", "7-sinf (Boltayev, Mahkamov, 2017), 4- va 7-darslar, 21- va 33-betlar"],
    slides=[
        dict(t='cover', icon='🔢', h="Sanoq sistemalari", p="Sonni bir sanoq sistemasidan boshqasiga o'tkazishni o'rganamiz."),
        dict(t='text', h="Siz buni allaqachon bilasiz", p="Soatda 60 daqiqa to'lganda soat bittaga oshadi — bu **60 lik** sanoq. Biz kundalik hayotda **10 lik** sanoqdan foydalanamiz. Kompyuter esa faqat ikkita raqamni biladi: **0 va 1**.", big='0 1 0 1 1 0 1'),
        dict(t='text', h="Asos = nechta raqam bor", p="Sanoq sistemasining **asosi** — undagi raqamlar soni. 16 likda raqamlar yetmaydi, shuning uchun harflar ham ishlatiladi.", svg=digits_table()),
        dict(t='steps', h="10 lik → 2 lik: 2 ga bo'lamiz", p="**45** sonini 2 lik sistemaga o'tkazamiz. Har safar 2 ga bo'lib, qoldiqni yozamiz.", steps=steps45 + [{'p': "Qoldiqlarni **pastdan yuqoriga** o'qiymiz: **45 = 101101₂**", 'ok': True}]),
        dict(t='quiz', q="13 sonini 2 lik sanoq sistemasiga o'tkazing.", o=['1101', '1011', '1110', '111'], a=0,
             e="13:2=6 (1), 6:2=3 (0), 3:2=1 (1), 1:2=0 (1). Pastdan yuqoriga: 1101."),
        dict(t='text', h="2 lik → 10 lik: o'rin qiymatlari", p="Har bir xona o'ngdan chapga 1, 2, 4, 8, 16, 32 … qiymatga ega. **1** turgan xonalarning qiymatini qo'shamiz.", svg=places_svg('101101')),
        dict(t='try', w='base', h="O'zing sinab ko'r", p="Son kiriting va sanoq sistemasini tanlang — har bir qadam ko'rinadi."),
        dict(t='text', h="Tezkor yo'l: 8 lik va 16 lik", p="8 lik raqam = **3 bit**, 16 lik raqam = **4 bit**. Ikkilik sonni o'ngdan boshlab guruhlarga bo'lib, har bir guruhni bitta raqamga aylantiramiz. **101101₂ → 2D₁₆** (bo'sh joy chapdan 0 bilan to'ldiriladi):", svg=group_svg('101101', 4, 16)),
        dict(t='quiz', q="11010110₂ sonini 16 lik sanoq sistemasida yozing.", o=['D6', '6D', 'C6', 'B6'], a=0,
             e="4 bitdan guruhlaymiz: 1101 | 0110 → 13 | 6 → D6."),
        dict(t='trap', h="Imtihon tuzog'i", wrong="13 = 1011₂ (qoldiqlar yuqoridan pastga o'qildi)", right="13 = 1101₂ (qoldiqlar pastdan yuqoriga)",
             p="Ikkinchi tuzoq: 16 likda «10» emas, **A** yoziladi. 1A₁₆ = 16 + 10 = 26."),
        dict(t='key', h="Eslab qolish kaliti", big="8 lik ↔ 3 bit\n16 lik ↔ 4 bit", p="Bu jadvalni bilsangiz, 2 lik, 8 lik va 16 lik orasida bo'lishsiz, bir zumda o'tkazasiz."),
        dict(t='quiz', q="Qaysi son eng katta?", o=['145₈', '1100100₂', '63₁₆', '99₁₀'], a=0,
             e="Hammasini 10 likka o'tkazamiz: 145₈ = 64+32+5 = 101; 1100100₂ = 100; 63₁₆ = 96+3 = 99; 99. Eng kattasi — 145₈."),
        dict(t='sum', h="Xulosa", list=["10 lik → boshqa: asosga ketma-ket bo'lish, qoldiqlar pastdan yuqoriga.",
                                         "Boshqa → 10 lik: raqam × asosning darajasi, keyin qo'shish.",
                                         "2 ↔ 8 ↔ 16: 3 va 4 bitlik guruhlar.", "16 likda A=10 … F=15."]),
    ])

# ---------- 2. Excel funksiyalari ----------
G = [['Ism', 'Matematika', 'Fizika'], ['Aziz', 72, 85], ['Barno', 91, 64], ['Dilshod', 58, 77], ['Gulnora', 84, 90], ['Jasur', 66, 59]]
math_ = [r[1] for r in G[1:]]; fiz = [r[2] for r in G[1:]]
assert sum(math_) == 371 and sum(fiz[0:4]) / 4 == 79 and max(math_) - min(math_) == 33
assert sum(1 for v in math_ if v > 70) == 3 and sum(1 for v in math_ if v >= 72) == 3
S = [['Mahsulot', 'Turi', 'Summa'], ['Daftar', 'kanselyariya', 12000], ['Olma', 'meva', 8000], ['Ruchka', 'kanselyariya', 5000], ['Nok', 'meva', 9000], ['Qalam', 'kanselyariya', 3000]]
assert sum(r[2] for r in S[1:] if r[1] == 'meva') == 17000 and sum(r[2] for r in S[1:] if r[1] == 'kanselyariya') == 20000
avg = sum(fiz) / 5
assert avg == 75.0

L['m2-7'] = dict(
    title="Excel: funksiyalar", min=14, exam='1–2 ta savol', sec='2. Kompyuter tizimlari va ofis',
    match=r"=\s*[A-Za-zА-Яа-я]{2,}\(|COUNTIF|SUMIF|AVERAGE|ROUND|СУММ|СРЗНАЧ|ЕСЛИ|funksiya", top='MS Excel',
    goal="Jadvalga qarab SUM, AVERAGE, MAX/MIN, COUNT, COUNTIF, SUMIF va IF natijasini topish.",
    book=["10-sinf (Fayziyeva va b., 2021), 12–14-darslar, 43–53-betlar", "8-sinf (Boltayev, Azamatov, 2015), 21- va 31–32-darslar, 98- va 128-betlar"],
    slides=[
        dict(t='cover', icon='📊', h="Excel: funksiyalar", p="Jadvalga qarab formula natijasini topishni o'rganamiz."),
        dict(t='text', h="Formula «=» bilan boshlanadi", p="**=SUM(B2:B6)** — B2 dan B6 gacha bo'lgan kataklar yig'indisi. Ikki nuqta **«:»** — oraliq (diapazon): B2, B3, B4, B5, B6 — **5 ta katak**.", svg=table_svg(G, hl=(6, 1))),
        dict(t='text', h="Eng kerakli 6 ta funksiya", list=["**SUM** (СУММ) — yig'indi", "**AVERAGE** (СРЗНАЧ) — o'rtacha qiymat", "**MAX / MIN** — eng katta / eng kichik",
                                                             "**COUNT** (СЧЁТ) — **sonli** kataklar soni", "**ROUND** (ОКРУГЛ) — yaxlitlash", "**IF** (ЕСЛИ) — shart bo'yicha tanlash"],
             p="Imtihonda funksiya nomlari ingliz yoki rus tilida bo'lishi mumkin. Argumentlar **«;»** bilan ajratiladi."),
        dict(t='steps', h="=AVERAGE(C2:C6) ni hisoblaymiz", p="Fizika ustuni (C) bo'yicha o'rtacha:", svg=table_svg(G),
             steps=[{'p': "Oraliqdagi qiymatlar: 85, 64, 77, 90, 59"}, {'p': "Yig'indi: 85 + 64 + 77 + 90 + 59 = **375**"}, {'p': "Kataklar soni: **5**"}, {'p': "O'rtacha: 375 : 5 = **75**", 'ok': True}]),
        dict(t='quiz', q="Jadvaldagi =MAX(B2:B6)-MIN(B2:B6) formulasi natijasi qancha?", svg=table_svg(G), o=['33', '91', '58', '149'], a=0,
             e="Matematika ustunida eng katta qiymat 91, eng kichigi 58: 91 − 58 = 33."),
        dict(t='text', h="COUNTIF — shart bilan sanash", p="**=COUNTIF(oraliq; \"shart\")** — shartga mos kataklar sonini beradi. Shart qo'shtirnoq ichida yoziladi: **\">80\"**, **\"<>0\"**, **\"Toshkent\"**."),
        dict(t='try', w='countif', h="O'zing sinab ko'r", p="Shartni o'zgartiring — mos kataklar yonadi va natija darhol hisoblanadi.", data=[72, 91, 58, 84, 66]),
        dict(t='text', h="SUMIF — shart bilan qo'shish", p="**=SUMIF(shart_oralig'i; \"shart\"; yig'indi_oralig'i)**. Masalan, faqat mevalar summasi: **=SUMIF(B2:B6;\"meva\";C2:C6)** = 8000 + 9000 = **17000**.", svg=table_svg(S)),
        dict(t='quiz', q="Jadvalda =SUMIF(B2:B6;\"kanselyariya\";C2:C6) natijasi qancha?", svg=table_svg(S), o=['20000', '17000', '3', '37000'], a=0,
             e="Kanselyariya qatorlari: Daftar 12000, Ruchka 5000, Qalam 3000. Yig'indi 20000."),
        dict(t='text', h="IF — agar … bo'lsa", p="**=IF(B2>=60;\"o'tdi\";\"o'tmadi\")** — shart rost bo'lsa birinchi qiymat, yolg'on bo'lsa ikkinchi qiymat chiqadi.", svg=if_svg()),
        dict(t='trap', h="Imtihon tuzoqlari", wrong="=COUNTIF(B2:B6;\">72\") — 72 ham sanaladi", right="«>72» 72 ni sanamaydi, «>=72» sanaydi",
             p="Yana: **COUNT** faqat sonlarni sanaydi, matnli kataklarni **COUNTA** sanaydi. **ROUND(2,45;1)** = 2,5 (5 dan boshlab yuqoriga)."),
        dict(t='key', h="Eslab qolish kaliti", big="IF  →  shart; rost; yolg'on\nCOUNTIF  →  qayerda; qanday", p="Sanash — COUNT…, qo'shish — SUM…, shart bilan — …IF."),
        dict(t='quiz', q="Jadvalda =ROUND(AVERAGE(C2:C6);0) natijasi qancha?", svg=table_svg(G), o=['75', '76', '74', '375'], a=0,
             e="O'rtacha 375 : 5 = 75; butungacha yaxlitlangani ham 75."),
        dict(t='sum', h="Xulosa", list=["Oraliq B2:B6 — 5 ta katak.", "SUM, AVERAGE, MAX/MIN, COUNT — butun oraliq bo'yicha.", "COUNTIF/SUMIF — faqat shartga mos kataklar.",
                                         "IF(shart; rost; yolg'on).", "«>» va «>=» farqiga e'tibor bering."]),
    ])

# ---------- 3. Blum taksonomiyasi ----------
L['m9-4'] = dict(
    title="Blum taksonomiyasi va baholash", min=12, exam='1–2 ta savol', sec='10. Pedagogik mahorat', top='Blum taksonomiyasi va baholash',
    match=r".", goal="Topshiriq qaysi bilish darajasiga mos ekanini va baholash turini aniqlash.",
    book=["R.A. Mavlonova, Umumiy pedagogika, VI bob", "Pedagogik mahorat jurnali, 2025-yil 8-son: Blum taksonomiyasi va baholash"],
    slides=[
        dict(t='cover', icon='🎯', h="Blum taksonomiyasi va baholash", p="Topshiriq qaysi darajada ekanini fe'lga qarab aniqlashni o'rganamiz."),
        dict(t='text', h="Nega kerak?", p="Dars maqsadi va savollar **qaysi darajadagi fikrlashni** talab qilishini bilsangiz, darsni to'g'ri rejalashtirasiz. Imtihonda esa «Bu topshiriq qaysi darajaga mos?» degan savollar muntazam uchraydi."),
        dict(t='text', h="6 ta daraja (qayta ko'rilgan, 2001)", p="Pastdan yuqoriga qarab fikrlash murakkablashadi. Yuqori daraja quyi darajalarga tayanadi.", svg=pyramid_svg()),
        dict(t='text', h="Fe'l darajani aytib beradi", list=["**Eslab qolish:** sanang, ayting, ta'riflang", "**Tushunish:** o'z so'zingiz bilan izohlang, misol keltiring",
                                                            "**Qo'llash:** hisoblang, bajaring, foydalaning", "**Tahlil qilish:** taqqoslang, farqlang, sababini toping",
                                                            "**Baholash:** asoslang, tanlang, xulosa chiqaring", "**Yaratish:** loyihalang, ishlab chiqing, yangisini tuzing"]),
        dict(t='classify', h="O'zing sinab ko'r", p="Har bir topshiriq uchun darajani tanlang.", opts=['Eslab qolish', 'Tushunish', "Qo'llash", 'Tahlil qilish', 'Baholash', 'Yaratish'],
             items=[["Klaviaturadagi tezkor tugmalarni sanab bering", 0], ["Yulduz topologiyasini o'z so'zingiz bilan tushuntiring", 1],
                    ["Baholar jadvali uchun COUNTIF formulasini yozing", 2], ["Ikki dasturning natijasi nega har xil ekanini aniqlang", 3],
                    ["Ikki saytni mezonlar bo'yicha solishtirib, yaxshisini asoslang", 4], ["Sinf uchun viktorina o'yinini loyihalang", 5]]),
        dict(t='quiz', q="«Dasturdagi xato qaysi qatorda ekanini toping va sababini tushuntiring» topshirig'i qaysi darajaga mos?", o=['Tahlil qilish', 'Eslab qolish', "Qo'llash", 'Yaratish'], a=0,
             e="Butunni qismlarga ajratish va sabab-oqibatni topish — tahlil."),
        dict(t='trap', h="Imtihon tuzog'i", wrong="Eng yuqori daraja — Baholash (1956-yilgi asl variant)", right="Qayta ko'rilgan taksonomiyada eng yuqori — Yaratish",
             p="1956-yilgi variantda «Sintez» va «Baholash» bor edi. 2001-yilda nomlar fe'lga aylantirildi va «Yaratish» eng yuqoriga chiqdi."),
        dict(t='text', h="Baholash turlari: qachon?", p="**Diagnostik** — o'qitishdan oldin, bilimni aniqlash uchun. **Formativ** — jarayonda, qayta aloqa berish va darsni moslashtirish uchun. **Summativ** — bosqich yakunida, natijani qayd etish uchun.", svg=assess_svg()),
        dict(t='quiz', q="Dars davomida o'qituvchi rangli kartochkalar bilan o'quvchilar tushunganini tekshirib, tushuntirishni o'zgartirdi. Bu qaysi baholash?", o=['Formativ', 'Summativ', 'Diagnostik', "O'z-o'zini baholash"], a=0,
             e="Jarayonda qayta aloqa olib, o'qitishni moslashtirish — formativ baholash."),
        dict(t='key', h="Eslab qolish kaliti", big="Fe'lga qarang!\nBoshida — diagnostik\nJarayonda — formativ\nOxirida — summativ", p="Topshiriq matnidagi fe'l darajani, vaqt esa baholash turini ko'rsatadi."),
        dict(t='sum', h="Xulosa", list=["6 daraja: eslab qolish → tushunish → qo'llash → tahlil → baholash → yaratish.", "Fe'l darajani aytib beradi.",
                                         "Qayta ko'rilgan variantda eng yuqori daraja — yaratish.", "Diagnostik — boshida, formativ — jarayonda, summativ — yakunda."]),
    ])


import lessons_m1, lessons_m2, lessons_m3, lessons_m4, lessons_m5, lessons_m67, lessons_m8, lessons_m9
import lessons_new, extras
for _m in (lessons_m1, lessons_m2, lessons_m3, lessons_m4, lessons_m5, lessons_m67, lessons_m8, lessons_m9, lessons_new):
    _m.add(L)
extras.apply(L)


def check(lid, d):
    import re
    re.compile(d['match'])
    for k, s in enumerate(d['slides']):
        t = s['t']; w = f'{lid} #{k} {t}'
        if t == 'quiz': assert 0 <= s['a'] < len(s['o']) and len(set(s['o'])) == len(s['o']), w
        if t == 'order': assert len(s['items']) >= 3 and len(set(s['items'])) == len(s['items']), w
        if t == 'match': assert len(s['pairs']) >= 2 and len({p[1].strip() for p in s['pairs']}) == len({p[0].strip() for p in s['pairs']}) == len(s['pairs']), w
        if t == 'multi': assert s['a'] and all(0 <= a < len(s['o']) for a in s['a']), w
        if t == 'input': assert s['ans'] and s.get('e'), w
        if t == 'tf': assert all(isinstance(x[1], bool) for x in s['items']), w
        if t == 'fill':
            assert len(s['opts']) == len(s['a']) and all(f'[[{g}]]' in s['code'] for g in range(len(s['a']))), w
            assert all(0 <= a < len(o) for a, o in zip(s['a'], s['opts'])), w
        if t == 'classify': assert all(0 <= it[1] < len(s['opts']) for it in s['items']), w
    assert d['slides'][0]['t'] == 'cover' and d['slides'][-1]['t'] == 'sum', lid


def build():
    mods = []
    for mid, sec, short, icon, color, q, titles in MODULES:
        lessons = []
        for i, t in enumerate(titles, 1):
            lid = f'{mid}-{i}'
            lessons.append(dict(id=lid, title=t, free=(i == 1) if FREE_FIRST else False, ready=lid in L))
        mods.append(dict(id=mid, sec=sec, title=short, icon=icon, color=color, q=q, lessons=lessons))
    les = {}
    order = sorted(L, key=lambda k: L[k].get('spec') or 9)   # aniqroq darslar lessonFor da birinchi tekshiriladi
    for lid in order:
        d = dict(L[lid]); d.pop('spec', None); d['id'] = lid; check(lid, d)
        les[lid] = d
    out = dict(v=1, modules=mods, lessons=les)
    json.dump(out, open(OUT, 'w'), ensure_ascii=False, separators=(',', ':'))
    print('modullar', len(mods), 'darslar', sum(len(m['lessons']) for m in mods), 'tayyor', len(les), 'hajm', os.path.getsize(OUT))


if __name__ == '__main__':
    build()
