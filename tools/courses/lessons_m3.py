"""3-modul: Mantiq va algoritmlar (2–8-darslar). Matnlar yangidan yozilgan, darsliklar faqat bet bilan havola qilinadi.
Barcha javoblar shu yerda hisoblab tekshiriladi (assert)."""
import itertools, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../visual'))
from vis import svg, run_logo, logo_svg, INK
from gen_logic import draw as gate_svg, ev
from gen_truth import tsvg
from flowlib import flowchart
from gen_robot import Field, run as robot_run, draw as robot_svg, fmt as robot_fmt, cell

SEC = '3. Mantiq va algoritmlar'
B9 = "9-sinf (Fayziyeva, Sayfurov, Xaytullayeva, 2020)"
B7 = "7-sinf (Fayziyeva, Sayfurov, Atamuratov, 2021)"


def b(n, base):
    s = ''
    while n:
        s = '0123456789ABCDEF'[n % base] + s; n //= base
    return s or '0'


def column_svg(a, c, op, res):
    """Ikkilik sonlarni ustun bo'lib qo'shish/ayirish rasmi."""
    w = max(len(a), len(c), len(res)) + 1; cw = 26; W = w * cw + 30
    def row(s, y, col=INK, bold=False):
        s = s.rjust(w)
        return ''.join(f'<text x="{24 + k * cw + cw / 2}" y="{y}" font-size="20" fill="{col}" text-anchor="middle" font-family="JetBrains Mono,monospace"{" font-weight=\"bold\"" if bold else ""}>{ch}</text>' for k, ch in enumerate(s) if ch != ' ')
    body = row(a, 30) + f'<text x="10" y="58" font-size="20" fill="{INK}">{op}</text>' + row(c, 58)
    body += f'<path d="M20 70H{W - 6}" stroke="{INK}" stroke-width="2"/>' + row(res, 96, '#0a8a5c', True)
    return svg(W, 108, body)


def truth_rows(f, n):
    return ''.join(str(int(f(*bits))) for bits in itertools.product([0, 1], repeat=n))


def add(L):
    # ================= m3-2: Sanoq sistemalarida amallar =================
    assert int('1011', 2) + int('110', 2) == int('10001', 2) == 17
    assert int('1100', 2) - int('101', 2) == int('111', 2)
    assert int('101', 2) * int('11', 2) == int('1111', 2)
    assert 0x1A + 0x2F == 0x49 and 0o57 + 0o25 == 0o104
    assert b(int('1101', 2) + int('111', 2), 2) == '10100'
    assert b(0xA + 0o12, 2) == '10100'
    eq20 = {'10100₂': 20, '24₈': 0o24, '14₁₆': 0x14, '22₈': 0o22, '10010₂': 18, '1A₁₆': 26}
    assert [k for k, v in eq20.items() if v == 20] == ['10100₂', '24₈', '14₁₆']
    L['m3-2'] = dict(
        title="Sanoq sistemalarida amallar", min=12, exam='1 ta savol', sec=SEC, top='Sanoq sistemalari', spec=1,
        match=r"yig.indi|ayirma|ko.paytma|\+|−|·|qo.sh|ayir",
        goal="Ikkilik sonlarni ustun bo'lib qo'shish, ayirish va ko'paytirish; turli asosdagi sonlar ustida amal bajarish.",
        book=[f"{B7}, 4-dars, 17-bet", "7-sinf (Boltayev, Mahkamov, 2017), 5-dars, 29-bet"],
        slides=[
            dict(t='cover', icon='➕', h="Ikkilikda hisoblaymiz", p="Kompyuter faqat 0 va 1 bilan qo'shadi. Siz ham 5 daqiqada o'rganasiz."),
            dict(t='text', h="Butun qoida — 4 qator", p="Ikkilik qo'shish o'nlikdagidan ham oson: raqam faqat ikkita. **1 + 1** da 2 hosil bo'ladi, ikkilikda bu **10** — ya'ni 0 yozib, 1 ni keyingi xonaga o'tkazamiz.",
                 big="0 + 0 = 0\n0 + 1 = 1\n1 + 1 = 10\n1 + 1 + 1 = 11"),
            dict(t='match', h="Juftini toping", pairs=[["1 + 1", "10"], ["1 + 1 + 1", "11"], ["10 − 1", "1"], ["11 + 1", "100"]],
                 e="Xonada 2 ga yetishimiz bilan «0 yoz, 1 ni ko'chir» qoidasi ishlaydi."),
            dict(t='steps', h="Ustun bo'lib qo'shamiz: 1011 + 110", p="O'ngdan chapga, xonama-xona yuramiz.", svg=column_svg('1011', '110', '+', '10001'),
                 steps=[{'p': "1-xona: 1 + 0 = **1**"}, {'p': "2-xona: 1 + 1 = 10 → **0** yozamiz, 1 ni eslab qolamiz"},
                        {'p': "3-xona: 0 + 1 + 1(eslab qolingan) = 10 → **0** yozamiz, yana 1 ko'chadi"},
                        {'p': "4-xona: 1 + 1(eslab qolingan) = 10 → **0**, 1 ko'chadi → yangi xona **1**"},
                        {'p': "Natija: **10001₂**. Tekshiruv: 11 + 6 = 17 = 16 + 1 ✓", 'ok': True}]),
            dict(t='input', q="1101₂ + 111₂ = ?₂", ans=['10100', '10100₂'], ph='ikkilik son', num=True,
                 hint="O'nlikka o'tkazib tekshiring: 1101₂ = 13, 111₂ = 7.", e="13 + 7 = 20 = 16 + 4 → 10100₂."),
            dict(t='text', h="Ayirish va ko'paytirish", p="Ayirishda «qarz olamiz»: 0 − 1 bo'lsa, chapdagi xonadan 1 olinadi va u bu xonada **2** ga teng bo'ladi. Ko'paytirish esa eng osoni: jadval faqat 0·0, 0·1, 1·1.",
                 list=["**1100₂ − 101₂ = 111₂** (12 − 5 = 7)", "**101₂ · 11₂ = 1111₂** (5 · 3 = 15)"], svg=column_svg('1100', '101', '−', '111')),
            dict(t='key', h="Imtihondagi eng tez yo'l", big="Hammasini 10 likka →\nhisobla →\nkerakli asosga qaytar",
                 p="Turli asosdagi sonlar aralash berilsa (masalan, A₁₆ + 12₈), avval o'nlikka o'tkazing. Ustun bo'lib qo'shish faqat bir xil asosda qulay."),
            dict(t='fill', h="Bo'sh joylarni to'ldiring", p="A₁₆ + 12₈ ni ikkilikda yozamiz.", code="A₁₆ = [[0]]\n12₈ = [[1]]\nYig'indi = 20 = [[2]]₂",
                 opts=[['10', '12', '16'], ['10', '12', '8'], ['10100', '10010', '11000']], a=[0, 0, 0],
                 e="A₁₆ = 10, 12₈ = 1·8 + 2 = 10, jami 20 = 10100₂."),
            dict(t='multi', q="Qaysi yozuvlar **20** soniga teng? Barchasini belgilang.", o=list(eq20), a=[0, 1, 2],
                 e="24₈ = 2·8 + 4 = 20; 14₁₆ = 16 + 4 = 20; 10100₂ = 20. 22₈ = 18, 10010₂ = 18, 1A₁₆ = 26."),
            dict(t='tf', h="Rostmi yoki yolg'on?", items=[["111₂ + 1₂ = 1000₂", True, "7 + 1 = 8 = 1000₂"], ["16 likda 9 + 1 = 10", False, "9 + 1 = A (o'n). «10» esa 16 ga teng."],
                                                          ["8 likda 7 + 1 = 10₈", True, "8 = 10₈"], ["1A₁₆ + 2F₁₆ = 49₁₆", True, "26 + 47 = 73 = 4·16 + 9"]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="1 + 1 = 2 deb yozish yoki ko'chishni unutish", right="Ikkilikda 2 raqami yo'q: 1 + 1 = 10, 1 + 1 + 1 = 11",
                 p="Javobni har doim o'nlik orqali tekshiring — 10 soniya oladi, ballni saqlaydi."),
            dict(t='quiz', q="57₈ + 25₈ = ?₈", o=['104', '102', '84', '7C'], a=0, lvl='qiyin', e="47 + 21 = 68 = 1·64 + 0·8 + 4 → 104₈. «84» — 8 likda 8 raqami bo'lmaydi."),
            dict(t='sum', h="Xulosa", list=["1 + 1 = 10, 1 + 1 + 1 = 11 — ko'chish qoidasi.", "Ayirishda qarz olingan 1 shu xonada 2 ga teng.",
                                             "Ko'paytirish = siljitib qo'shish.", "Aralash asoslarda — o'nlik orqali hisoblang."]),
        ])

    # ================= m3-3: Mantiqiy amallar va rostlik jadvali =================
    imp = truth_rows(lambda a, c: (not a) or c, 2); eqv = truth_rows(lambda a, c: a == c, 2)
    assert imp == '1101' and eqv == '1001'
    ex1 = truth_rows(lambda a, c: a and not c, 2); assert ex1 == '0010'
    L['m3-3'] = dict(
        title="Mantiqiy amallar va rostlik jadvali", min=13, exam='1–2 ta savol', sec=SEC, top='Mantiq', spec=3,
        match=r"rostlik|kon.yunksiya|diz.yunksiya|inversiya|implikatsiya|ekvivalen|De Morgan|\bVA\b|\bYOKI\b|\bEMAS\b|AND|OR|NOT|∧|∨|¬",
        goal="VA, YOKI, EMAS, implikatsiya va ekvivalensiya amallarini bilish, rostlik jadvalini tuzish.",
        book=[f"{B9}, 1–4-darslar, 5–13-betlar", "8-sinf (Boltayev, Azamatov, 2015), 4-dars, 22-bet"],
        slides=[
            dict(t='cover', icon='🔀', h="Rost yoki yolg'on", p="Mantiq — kompyuterning «ha/yo'q» tili. Beshta amal, bitta jadval."),
            dict(t='text', h="Mulohaza: 1 yoki 0", p="Mulohaza — rost (**1**) yoki yolg'on (**0**) bo'la oladigan gap. «Toshkent — poytaxt» — 1. «5 > 9» — 0. «Bugun nima o'qiymiz?» — mulohaza emas (savol)."),
            dict(t='tf', h="Mulohazami?", items=[["«3 + 4 = 8»", True, "Yolg'on bo'lsa ham mulohaza — qiymati 0."], ["«Eshikni yoping!»", False, "Buyruq rost ham, yolg'on ham emas."],
                                                 ["«x > 5»", False, "x noma'lum — qiymatini aytib bo'lmaydi (bu predikat)."], ["«Bir kilobayt 1024 bayt»", True, "Rost mulohaza."]]),
            dict(t='text', h="Uchta asosiy amal", list=["**VA (∧, kon'yunksiya)** — ikkalasi ham 1 bo'lsagina 1. «Ko'paytirish»: 1·1 = 1.",
                                                     "**YOKI (∨, diz'yunksiya)** — kamida bittasi 1 bo'lsa 1. Faqat 0 ∨ 0 = 0.",
                                                     "**EMAS (¬, inversiya)** — qiymatni teskarisiga aylantiradi."]),
            dict(t='try', w='logic', h="O'zing sinab ko'r", p="Tugmalarni bosib A va B ni o'zgartiring. Lampa qachon yonadi?", vars=['A', 'B'], expr="A && !B", label='A ∧ ¬B'),
            dict(t='text', h="Yana ikki amal", list=["**Implikatsiya (A → B)** — «agar A bo'lsa, B». Faqat **1 → 0** holatda yolg'on.",
                                                  "**Ekvivalensiya (A ↔ B)** — qiymatlar bir xil bo'lsa 1."],
                 svg=tsvg(['A', 'B'], imp), p="Yodda tutish uchun: va'da «Agar 5 olsang, telefon olib beraman». Faqat 5 olib, telefon olmasang — va'da buzildi (1 → 0 = 0). Rasmda A → B jadvali."),
            dict(t='match', h="Amal ↔ qachon 1?", pairs=[["A ∧ B", "ikkalasi 1 bo'lsa"], ["A ∨ B", "kamida bittasi 1 bo'lsa"], ["A → B", "1 → 0 dan boshqa hamma holatda"], ["A ↔ B", "qiymatlar teng bo'lsa"]],
                 e="Implikatsiya va ekvivalensiyani shu jadvaldan yodlab olish yetarli."),
            dict(t='key', h="Satrlar soni", big="n ta o'zgaruvchi →\n2ⁿ ta satr", p="2 o'zgaruvchi — 4 satr, 3 — 8 satr, 4 — 16 satr. Ustunlar soni = o'zgaruvchilar + oraliq amallar + natija."),
            dict(t='input', q="4 ta o'zgaruvchili mantiqiy ifodaning rostlik jadvalida nechta satr (qiymatlar to'plami) bor?", ans=['16'], num=True, hint="2 ni o'zgaruvchilar soni marta ko'paytiring.", e="2⁴ = 16."),
            dict(t='order', h="Amallar ketma-ketligi", p="Qavssiz ifodada qaysi amal birinchi bajariladi? Tartib bilan bosing.", items=['EMAS (¬)', 'VA (∧)', 'YOKI (∨)', 'Implikatsiya (→)', 'Ekvivalensiya (↔)'],
                 e="Xuddi arifmetikadagidek: ¬ — «minus belgisi», ∧ — «ko'paytirish», ∨ — «qo'shish»."),
            dict(t='quiz', q="A = 1, B = 0, C = 1 bo'lsa, ¬A ∨ B ∧ C ifodaning qiymati?", o=['0', '1', 'aniqlab bo\'lmaydi', '2'], a=0,
                 e="Avval ¬A = 0, keyin B ∧ C = 0 ∧ 1 = 0, oxirida 0 ∨ 0 = 0."),
            dict(t='trap', h="Imtihon tuzog'i", wrong="¬(A ∧ B) = ¬A ∧ ¬B", right="¬(A ∧ B) = ¬A ∨ ¬B  (De Morgan qonuni)",
                 p="Inkor qavsga kirganda amal **almashadi**: VA ↔ YOKI. Xuddi shunday ¬(A ∨ B) = ¬A ∧ ¬B."),
            dict(t='multi', q="Qaysi holatlarda **A → B** yolg'on? (A, B)", o=['(1, 0)', '(0, 1)', '(0, 0)', '(1, 1)'], a=[0], lvl='qiyin',
                 e="Implikatsiya faqat bitta holatda — rost asosdan yolg'on xulosa chiqqanda (1 → 0) yolg'on."),
            dict(t='sum', h="Xulosa", list=["∧ — ikkalasi 1; ∨ — kamida bittasi 1; ¬ — teskari.", "A → B faqat 1 → 0 da yolg'on; A ↔ B teng bo'lsa rost.",
                                             "Satrlar soni 2ⁿ.", "Tartib: ¬, ∧, ∨, →, ↔. De Morgan: inkor amalni almashtiradi."]),
        ])

    # ================= m3-4: Mantiqiy sxemalar =================
    e1 = ('OR', ('AND', 'A', 'B'), ('NOT', 'C'))
    assert ev(e1, dict(A=1, B=0, C=0)) == 1 and ev(e1, dict(A=1, B=1, C=1)) == 1 and ev(e1, dict(A=0, B=1, C=1)) == 0
    e2 = ('NOT', ('OR', 'A', 'B'))
    e3 = ('AND', ('NOT', 'A'), ('OR', 'B', 'C'))
    zeros3 = [bits for bits in itertools.product([0, 1], repeat=3) if ev(e3, dict(zip('ABC', bits))) == 1]
    assert zeros3 == [(0, 0, 1), (0, 1, 0), (0, 1, 1)]
    L['m3-4'] = dict(
        title="Mantiqiy sxemalar", min=12, exam='1 ta savol', sec=SEC, top='Mantiq', spec=1,
        match=r"sxema|ventil|element|XOR|NAND|NOR",
        goal="VA, YOKI, EMAS elementlarini tanish, sxemadan ifoda yozish va chiqish qiymatini topish.",
        book=[f"{B9}, 5–6-darslar, 14-bet"],
        slides=[
            dict(t='cover', icon='🔌', h="Mantiqiy sxemalar", p="Protsessor ichida milliardlab kichik «darvoza» bor. Ularning uchtasini bilsangiz, istalgan sxemani o'qiysiz."),
            dict(t='text', h="Uch xil element", list=["**&** yozilgan to'rtburchak — VA elementi", "**1** yozilgan to'rtburchak — YOKI elementi (≥1 degani)",
                                                     "Chiqishdagi kichik **doiracha** — EMAS (inversiya)"],
                 svg=gate_svg(e2), p="Rasmda: A va B YOKI elementiga kiradi, chiqishdagi doiracha natijani teskari qiladi → F = ¬(A ∨ B)."),
            dict(t='match', h="Belgi ↔ amal", pairs=[["&", "kon'yunksiya (VA)"], ["1", "diz'yunksiya (YOKI)"], ["chiqishdagi doiracha", "inversiya (EMAS)"]], e="Bu — darsliklardagi GOST belgilari."),
            dict(t='text', h="Yana uchta element", list=["**VA-EMAS (NAND)** — VA natijasining inkori: faqat 1 va 1 da **0**.", "**YOKI-EMAS (NOR)** — YOKI natijasining inkori: faqat 0 va 0 da **1**.",
                                                          "**XOR (istisno qiluvchi YOKI)** — kirishlar **har xil** bo'lsa 1."]),
            dict(t='tf', h="Tez tekshiruv", items=[["NAND elementi A = 1, B = 1 da 0 beradi", True, "¬(1 ∧ 1) = 0"], ["NOR elementi A = 0, B = 1 da 1 beradi", False, "¬(0 ∨ 1) = 0; NOR faqat 0, 0 da 1."],
                                                   ["XOR elementi A = 1, B = 1 da 1 beradi", False, "Kirishlar bir xil — XOR = 0."], ["EMAS elementining bitta kirishi bor", True, ""]]),
            dict(t='try', w='logic', h="Sxemani jonlantiring", p="A, B, C ni bosib almashtiring — lampa va jadvaldagi satr birga o'zgaradi.", svg=gate_svg(e1),
                 vars=['A', 'B', 'C'], expr="(A && B) || !C", label='(A ∧ B) ∨ ¬C'),
            dict(t='steps', h="Sxemani o'qish: chapdan o'ngga", p="A = 0, B = 1, C = 1 bo'lsa, yuqoridagi sxemaning chiqishi qancha?", steps=[
                {'p': "VA elementi: A ∧ B = 0 ∧ 1 = **0**"}, {'p': "Inversiya: ¬C = ¬1 = **0**"}, {'p': "YOKI elementi: 0 ∨ 0 = **0**"},
                {'p': "Javob: **F = 0**. Qoida: har elementning chiqishini kirishlarining ustiga yozib boring.", 'ok': True}]),
            dict(t='quiz', q="Sxema: F = ¬A ∧ (B ∨ C). A = 0, B = 0, C = 1 bo'lsa F = ?", o=['1', '0', '2', 'aniqlanmaydi'], a=0, svg=gate_svg(e3),
                 e="¬A = 1, B ∨ C = 1, 1 ∧ 1 = 1."),
            dict(t='multi', q="F = ¬A ∧ (B ∨ C) sxemasi qaysi kirishlarda **1** beradi? (A, B, C)", o=['(0, 0, 1)', '(0, 1, 0)', '(0, 1, 1)', '(1, 1, 1)', '(0, 0, 0)'], a=[0, 1, 2],
                 e="A = 0 bo'lishi shart, B va C dan kamida bittasi 1: (0,0,1), (0,1,0), (0,1,1)."),
            dict(t='fill', h="Sxemadan ifoda yozing", p="Sxema: A va B «&» elementiga kiradi, natija va C «1» elementiga kiradi, chiqishda doiracha bor.",
                 code="F = [[0]]( (A [[1]] B) [[2]] C )", opts=[['¬', '', '1'], ['∧', '∨', '→'], ['∨', '∧', '↔']], a=[0, 0, 0],
                 e="Ichkaridan tashqariga: (A ∧ B), keyin ∨ C, oxirgi doiracha — butun ifodaning inkori."),
            dict(t='trap', h="Imtihon tuzog'i", wrong="Doirachani kirishga tegishli deb o'ylash", right="Doiracha qayerda tursa, o'sha simdagi qiymatni teskari qiladi",
                 p="Doiracha element **chiqishida** bo'lsa — butun natija inkor qilinadi; **kirishida** bo'lsa — faqat shu kirish."),
            dict(t='key', h="Eslab qolish kaliti", big="& → VA\n1 → YOKI\n○ → EMAS", p="Sxemani chapdan o'ngga, ifodani ichkaridan tashqariga o'qing."),
            dict(t='sum', h="Xulosa", list=["& — VA, 1 — YOKI, doiracha — EMAS.", "Har element chiqishini yozib, chapdan o'ngga yuring.",
                                             "Ifoda ichki qavsdan tashqariga qarab yig'iladi.", "Doiracha faqat o'zi turgan simga ta'sir qiladi."]),
        ])

    # ================= m3-5: Mantiqiy masalalar =================
    # Deraza: faqat bittasi rost gapirgan
    names = ['Ali', 'Bobur', 'Vali']
    sols = []
    for g in names:   # g — aybdor
        says = [g == 'Bobur', g != 'Bobur', g != 'Vali']  # Ali: Bobur sindirdi; Bobur: men emas; Vali: men emas
        if sum(says) == 1:
            sols.append(g)
    assert sols == ['Vali']
    # Uch do'st sport turlari
    sp = []
    for p in itertools.permutations(['futbol', 'shaxmat', 'suzish']):
        d = dict(zip(['Aziz', 'Bek', 'Sardor'], p))
        if d['Aziz'] != 'futbol' and d['Aziz'] != 'suzish' and d['Bek'] != 'suzish':
            sp.append(d)
    assert sp == [dict(Aziz='shaxmat', Bek='futbol', Sardor='suzish')]
    L['m3-5'] = dict(
        title="Mantiqiy masalalar", min=12, exam='1 ta savol', sec=SEC, top='Mantiq', spec=1,
        match=r"rost gapir|yolg.on gapir|faqat bittasi rost|sindirdi|bittadan bo.lib|har biri har xil|aybdor",
        goal="«Kim rost gapirdi?», «Kim qaysi ishni qiladi?» turidagi masalalarni farazlar va jadval usuli bilan yechish.",
        book=[f"{B9}, 1–3-darslar, 5–10-betlar"],
        slides=[
            dict(t='cover', icon='🕵️', h="Detektiv bo'lamiz", p="Mantiqiy masalalarni yechishning ikkita ishonchli usuli bor. Ikkalasini ham o'rganamiz."),
            dict(t='text', h="1-usul: «Faraz qil va tekshir»", list=["Har bir variantni bittadan **faraz** qiling (masalan, «aybdor — Ali»).", "Shu farazda har bir gapning rost yoki yolg'onligini hisoblang.",
                                                                        "Shartga mos kelgan **yagona** variant — javob."]),
            dict(t='steps', h="Derazani kim sindirdi?", p="Ali: «Bobur sindirdi». Bobur: «Men sindirmadim». Vali: «Men sindirmadim». Ma'lumki, **faqat bittasi rost** gapirgan.", steps=[
                {'p': "Faraz: aybdor **Ali**. Ali — yolg'on, Bobur — rost, Vali — rost → 2 ta rost ✗"},
                {'p': "Faraz: aybdor **Bobur**. Ali — rost, Bobur — yolg'on, Vali — rost → 2 ta rost ✗"},
                {'p': "Faraz: aybdor **Vali**. Ali — yolg'on, Bobur — rost, Vali — yolg'on → 1 ta rost ✓"},
                {'p': "Javob: derazani **Vali** sindirgan, rostni faqat Bobur aytgan.", 'ok': True}]),
            dict(t='text', h="2-usul: jadval", p="Odamlar va variantlar ko'p bo'lsa, jadval chizing: satrlar — odamlar, ustunlar — variantlar. Mumkin emasini **✗**, aniqini **✓** bilan belgilang. Har satr va ustunda faqat bitta ✓ bo'ladi."),
            dict(t='match', h="Jadval bilan yeching", p="Aziz, Bek va Sardor — futbol, shaxmat, suzish bilan shug'ullanadi (har biri bittasi). Aziz futbol ham, suzish ham o'ynamaydi. Bek suzmaydi. Kim nima bilan shug'ullanadi?",
                 pairs=[['Aziz', 'shaxmat'], ['Bek', 'futbol'], ['Sardor', 'suzish']],
                 e="Aziz uchun faqat shaxmat qoldi. Bek suzmaydi, shaxmat band → futbol. Sardorga suzish qoldi."),
            dict(t='tf', h="Mantiqiy xulosa to'g'rimi?", items=[
                ["«Barcha dasturchilar ingliz tilini biladi. Sardor ingliz tilini biladi.» Demak, Sardor — dasturchi.", False, "Teskarisi kelib chiqmaydi: ingliz tilini dasturchi bo'lmaganlar ham biladi."],
                ["«Yomg'ir yog'sa, yo'l ho'l bo'ladi. Yo'l quruq.» Demak, yomg'ir yog'magan.", True, "A → B va ¬B dan ¬A kelib chiqadi."],
                ["«Agar 5 olsang, kino. Kinoga bordik.» Demak, 5 olingan.", False, "Kinoga boshqa sabab bilan ham borilgan bo'lishi mumkin."]]),
            dict(t='quiz', q="Uch quti bor: biri «olma», biri «nok», biri «aralash» deb yozilgan, ammo **barcha yorliqlar noto'g'ri**. «Aralash» qutisidan bitta meva oldingiz — olma chiqdi. «Aralash» qutisida aslida nima bor?",
                 o=['Faqat olma', 'Faqat nok', 'Aralash', 'Aniqlab bo\'lmaydi'], a=0, lvl='qiyin',
                 e="Yorliq noto'g'ri — demak bu quti aralash emas. Olma chiqdi — demak bu faqat olma qutisi."),
            dict(t='order', h="Yechish algoritmi", p="Mantiqiy masalani yechish qadamlarini tartiblang.", items=["Shartni o'qib, odamlar va variantlarni yozing", "Har bir variantni faraz qiling",
                                                                                                          "Har gapning rost/yolg'onini tekshiring", "Shartga mos yagona variantni tanlang", "Javobni shartga qo'yib tekshiring"]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="Birinchi mos kelgan variantda to'xtash", right="Barcha variantlarni tekshirish — javob yagona bo'lishi kerak",
                 p="Agar ikkita variant mos kelsa, shartni noto'g'ri o'qigansiz."),
            dict(t='key', h="Eslab qolish kaliti", big="Faraz → hisobla →\nfaqat bittasi qolsin", p="Kam variantli masalalarda faraz, ko'p odamli masalalarda jadval usuli tezroq."),
            dict(t='sum', h="Xulosa", list=["Har variantni faraz qilib, rost gaplar sonini sanang.", "Ko'p odamli masalada jadval: har satr va ustunda bitta ✓.",
                                             "A → B va ¬B dan ¬A kelib chiqadi; B dan A kelib chiqmaydi.", "Javobni shartga qaytarib tekshiring."]),
        ])

    # ================= m3-6: Algoritm xossalari va turlari =================
    L['m3-6'] = dict(
        title="Algoritm xossalari va turlari", min=11, exam='1–2 ta savol', sec=SEC, top='Algoritmlar', spec=2,
        match=r"xossa|diskret|ommaviy|natijaviy|tushunarli|aniqlik|determin|chiziqli|tarmoqlanuv|takrorlanuv|algoritm tushunchasi|tasvirlash usul",
        goal="Algoritmning 5 ta xossasini va 3 ta turini misoldan tanib olish.",
        book=[f"{B9}, 13–14-darslar, 28-bet; 20- va 22-darslar, 38–41-betlar"],
        slides=[
            dict(t='cover', icon='🧭', h="Algoritm nima?", p="Choy damlash ham, navigator ham — algoritm. Uning «sog'lom» bo'lishi uchun 5 ta xossa kerak."),
            dict(t='text', h="Ta'rif", p="**Algoritm** — ijrochi bajarishi kerak bo'lgan, maqsadga olib boruvchi aniq buyruqlar ketma-ketligi. Ijrochi — odam, robot yoki kompyuter.", big="ijrochi + buyruqlar + natija"),
            dict(t='text', h="5 ta xossa", list=["**Diskretlik** — algoritm alohida qadamlarga bo'lingan.", "**Tushunarlilik** — ijrochi har bir buyruqni bajara oladi.",
                                                  "**Aniqlik (determinanlik)** — har buyruq bir ma'noli; bir xil kirishda doim bir xil natija.",
                                                  "**Natijaviylik** — chekli qadamdan so'ng natija olinadi.", "**Ommaviylik** — bir xil turdagi ko'plab masalalarga yaraydi."]),
            dict(t='match', h="Xossa ↔ misol", pairs=[["Retseptda «biroz tuz soling» degan qadam bor — buzilgan xossa", "Aniqlik"],
                                                      ["Kvadrat tenglama formulasi istalgan a, b, c uchun ishlaydi", "Ommaviylik"],
                                                      ["Robotga u bilmaydigan «uch!» buyrug'i berildi — buzilgan xossa", "Tushunarlilik"],
                                                      ["Sikl hech qachon tugamaydi — buzilgan xossa", "Natijaviylik"],
                                                      ["Yo'riqnoma 1, 2, 3 … qadamlarga ajratilgan", "Diskretlik"]],
                 e="«Biroz» — har kim har xil tushunadi (aniqlik); cheksiz sikl — natija yo'q (natijaviylik)."),
            dict(t='text', h="3 ta tur", list=["**Chiziqli** — buyruqlar ketma-ket, bir marta bajariladi.", "**Tarmoqlanuvchi** — shartga qarab yo'llardan biri tanlanadi.",
                                                "**Takrorlanuvchi (sikl)** — buyruqlar guruhi bir necha marta bajariladi."],
                 svg=flowchart([('in', 'x ni kiritish'), ('if', 'x ≥ 0?', [('out', '«musbat»')], [('out', '«manfiy»')])]),
                 p="Rasmda tarmoqlanuvchi algoritm: romb ikki yo'lga ajratadi."),
            dict(t='classify', h="Turini aniqlang", p="Har bir vaziyat qaysi turdagi algoritm?", opts=['Chiziqli', 'Tarmoqlanuvchi', 'Takrorlanuvchi'],
                 items=[["Choynakka suv quy, qaynat, choy sol", 0], ["Svetofor qizil bo'lsa to'xta, aks holda yur", 1], ["Har bir o'quvchining bahosini jurnalga yoz", 2],
                        ["Parol to'g'ri bo'lsa kirish, aks holda xato", 1], ["10 marta o'tirib-tur", 2], ["Kvadrat yuzini S = a·a bilan hisobla", 0]]),
            dict(t='text', h="Tasvirlash usullari", list=["So'z bilan (oddiy til)", "Blok-sxema (grafik)", "Psevdokod (yarim formal yozuv)", "Dasturlash tilida", "Formula va jadval ko'rinishida"]),
            dict(t='tf', h="Rostmi?", items=[["Har qanday algoritm albatta natija berishi kerak", True, "Bu natijaviylik xossasi."],
                                              ["Sikl ichida shart bo'lsa, algoritm chiziqli bo'ladi", False, "Sikl va shart bor — u chiziqli emas."],
                                              ["Ommaviylik — bitta aniq masalani yechish demakdir", False, "Aksincha: bir xil turdagi ko'p masala."]]),
            dict(t='trap', h="Imtihon tuzog'i", wrong="«Aniqlik» va «tushunarlilik» bir xil", right="Tushunarlilik — ijrochi buyruqni biladi; aniqlik — buyruq bir ma'noli",
                 p="«Bir xil, bir ma'noli tushunilishi kerak» degan ta'rif — **aniqlik (determinanlik)**."),
            dict(t='quiz', q="«Har bir buyruq bir xil, bir ma'noli tushunilishi kerak» — bu qaysi xossa?", o=['Aniqlik', 'Diskretlik', 'Ommaviylik', 'Natijaviylik'], a=0,
                 e="Bir ma'nolilik — aniqlik (determinanlik)."),
            dict(t='key', h="Eslab qolish kaliti: «DATNO»", big="Diskretlik · Aniqlik ·\nTushunarlilik · Natijaviylik ·\nOmmaviylik", p="Turlari esa — ChTT: chiziqli, tarmoqlanuvchi, takrorlanuvchi."),
            dict(t='sum', h="Xulosa", list=["Algoritm — ijrochi uchun aniq buyruqlar ketma-ketligi.", "5 xossa: diskretlik, aniqlik, tushunarlilik, natijaviylik, ommaviylik.",
                                             "3 tur: chiziqli, tarmoqlanuvchi, takrorlanuvchi.", "5 tasvirlash usuli: so'z, blok-sxema, psevdokod, dastur, formula/jadval."]),
        ])

    # ================= m3-7: Blok-sxema va psevdokod =================
    def trace_k(x, lim):
        k = 0
        while x > lim:
            x //= 2; k += 1
        return k
    assert trace_k(50, 5) == 4
    s7 = 0
    for i in range(1, 11):
        if i % 3 == 0:
            s7 += i
    assert s7 == 18
    fc_loop = flowchart([('set', 'x ← 50'), ('set', 'k ← 0'), ('while', 'x > 5?', [('set', 'x ← x div 2'), ('set', 'k ← k + 1')]), ('out', 'k ni chiqarish')])
    fc_for = flowchart([('set', 's ← 0'), ('for', 'i', 1, 10, [('if', 'i mod 3 = 0?', [('set', 's ← s + i')], None)]), ('out', 's ni chiqarish')])
    L['m3-7'] = dict(
        title="Blok-sxema va psevdokod", min=14, exam='2–3 ta savol', sec=SEC, top='Algoritmlar', spec=3,
        match=r"blok-?sxema|psevdokod|romb|parallelogramm|oval|to.rtburchak|div|mod|natija(si)? qanday|nechaga teng|qiymati",
        goal="Blok-sxema shakllarini bilish va sikl/shartli algoritmni qadamma-qadam bajarib natijani topish.",
        book=["6-sinf (Fayziyeva, Sayfurov va b., 2021), 12-dars, 63-bet", f"{B9}, 15–24-darslar, 30–46-betlar"],
        slides=[
            dict(t='cover', icon='🔷', h="Blok-sxemani o'qiymiz", p="Imtihonda eng ko'p ball beradigan mavzulardan biri. Sir — jadval bilan «qo'lda bajarish»."),
            dict(t='match', h="Shakl ↔ vazifa", pairs=[["Oval", "boshlash / tugash"], ["Parallelogramm", "kiritish / chiqarish"], ["To'rtburchak", "amal (hisoblash, o'zlashtirish)"],
                                                        ["Romb", "shart tekshirish"], ["Strelka", "bajarilish yo'nalishi"]],
                 e="Rombdan har doim ikki chiqish bor: «ha» va «yo'q»."),
            dict(t='text', h="Psevdokod lug'ati", list=["**x ← 5** yoki **x := 5** — x ga 5 ni yozish (o'zlashtirish)", "**a div b** — butun bo'lish: 17 div 5 = 3",
                                                        "**a mod b** — qoldiq: 17 mod 5 = 2", "**toki (shart) bajar** — shart rost ekan, takrorla", "**i = 1 dan n gacha** — sanoqli sikl"]),
            dict(t='input', q="47 div 10 + 47 mod 10 = ?", ans=['11'], num=True, hint="div — butun qism, mod — qoldiq.", e="47 div 10 = 4, 47 mod 10 = 7, 4 + 7 = 11."),
            dict(t='steps', h="Iz jadvali: qo'lda bajaramiz", p="Har bir qadamdan keyin o'zgaruvchilarni yozib boramiz. Algoritm nima chiqaradi?", svg=fc_loop, steps=[
                {'p': "Boshida: x = 50, k = 0. Shart 50 > 5 — **ha**"}, {'p': "x = 25, k = 1. 25 > 5 — ha"}, {'p': "x = 12, k = 2. 12 > 5 — ha"},
                {'p': "x = 6, k = 3. 6 > 5 — ha"}, {'p': "x = 3, k = 4. 3 > 5 — **yo'q** → sikldan chiqamiz"},
                {'p': "Chiqarildi: **k = 4**", 'ok': True}]),
            dict(t='input', q="Blok-sxema bajarilgach, s ning qiymati nechaga teng?", svg=fc_for, ans=['18'], num=True,
                 hint="1 dan 10 gacha 3 ga bo'linadigan sonlarni qo'shing.", e="3 + 6 + 9 = 18."),
            dict(t='order', h="Blok-sxemani yig'ing", p="«Ikki sondan kattasini chiqarish» algoritmi bloklarini tartib bilan bosing.",
                 items=['Boshlash', 'a, b ni kiritish', 'a > b?', 'a yoki b ni chiqarish', 'Tugash'], e="Kiritish → shart → chiqarish. Oval bilan boshlanib, oval bilan tugaydi."),
            dict(t='fill', h="Psevdokoddagi bo'shliqni to'ldiring", p="Algoritm n sonining raqamlari yig'indisini hisoblaydi.",
                 code="s ← 0\ntoki n > 0 bajar\n   s ← s + n [[0]] 10\n   n ← n [[1]] 10\nchiqar s", opts=[['mod', 'div', '·'], ['div', 'mod', '−']], a=[0, 0],
                 e="Oxirgi raqam — n mod 10; uni tashlash — n div 10."),
            dict(t='trap', h="Imtihon tuzog'i", wrong="Sikl shartini tekshirmasdan bir qadam ortiq bajarish", right="Har aylanishdan oldin shartni qayta tekshirish",
                 p="«Toki» siklida shart **boshida** tekshiriladi: boshidayoq yolg'on bo'lsa, tana bir marta ham bajarilmaydi."),
            dict(t='quiz', q="x ← 7; agar x mod 2 = 0 bo'lsa y ← x div 2, aks holda y ← 3·x + 1. y = ?", o=['22', '3', '21', '4'], a=0,
                 e="7 toq → y = 3·7 + 1 = 22."),
            dict(t='key', h="Eslab qolish kaliti", big="Iz jadvali chiz:\nqadam | x | k | shart", p="Hech qachon «boshda» hisoblamang — jadval xatoni 0 ga tushiradi."),
            dict(t='sum', h="Xulosa", list=["Oval — boshlash/tugash, parallelogramm — kiritish/chiqarish, to'rtburchak — amal, romb — shart.",
                                             "div — butun qism, mod — qoldiq.", "Iz jadvali: har qadamdan keyin o'zgaruvchilarni yozing.", "«Toki» siklida shart har aylanish boshida tekshiriladi."]),
        ])

    # ================= m3-8: Ijrochilar: Robot va LOGO =================
    segs5, end5, dist5, turns5 = run_logo('REPEAT 5 [FD 60 RT 72]')
    assert abs(turns5 - 360) < 1e-6 and abs(dist5 - 300) < 1e-6
    segs_star, _, _, turns_star = run_logo('REPEAT 5 [FD 80 RT 144]'); assert abs(turns_star - 720) < 1e-6
    sq = run_logo('REPEAT 4 [FD 50 RT 90]')
    fld = Field(4, 6, [frozenset({(1, 3), (1, 4)}), frozenset({(2, 3), (2, 4)})])
    prog = [('while', ("o'ngda", 'erkin'), [('cmd', "bo'ya"), ('cmd', "o'ngga")]), ('cmd', "bo'ya")]
    painted, endp = robot_run(fld, prog, (1, 0))
    assert len(painted) == 4 and cell(endp) == 'D2'
    L['m3-8'] = dict(
        title="Ijrochilar: Robot va LOGO", min=13, exam='1–2 ta savol', sec=SEC, secs=[SEC, "4. Dasturlash va ma'lumotlar"], top=['Algoritmlar', 'Scratch / LOGO'], spec=1,
        match=r"robot|toshbaqa|LOGO|REPEAT \d+ \[|\bFD \d|\bRT \d|\bLT \d|ijrochi",
        goal="Robot va LOGO toshbaqasining buyruqlarini bajarib, natijani (katak, shakl, yo'l uzunligi) aniqlash.",
        book=[f"{B9}, 15–24-darslar, 30–46-betlar", "Bank savollaridagi LOGO va Robot shartlari"],
        slides=[
            dict(t='cover', icon='🐢', h="Robot va toshbaqa", p="Ikki ijrochi — ikki o'yin. Buyruqlarni boshingizda «o'ynatishni» o'rganamiz."),
            dict(t='text', h="LOGO toshbaqasi", list=["**FD n** — n qadam oldinga (iz qoldiradi)", "**BK n** — orqaga", "**RT α / LT α** — o'ngga / chapga α gradusga burilish",
                                                       "**PU / PD** — peroni ko'tarish / tushirish (iz qoldirmaslik / qoldirish)", "**REPEAT n [ … ]** — qavs ichini n marta takrorlash"],
                 svg=logo_svg(sq[0], 120), p="Rasm: REPEAT 4 [FD 50 RT 90] — kvadrat."),
            dict(t='try', w='turtle', n=5, a=72, h="Toshbaqani boshqaring", p="Takrorlar soni va burchakni o'zgartiring. Qachon shakl yopiladi?"),
            dict(t='key', h="Muntazam ko'pburchak formulasi", big="REPEAT n [FD a RT 360/n]", p="Toshbaqa to'liq aylanganda jami burilish 360°. Yulduz uchun jami 720° (masalan, RT 144 besh marta)."),
            dict(t='input', q="Muntazam oltiburchak chizish uchun REPEAT 6 [FD 40 RT ?] — burchak nechaga teng?", ans=['60'], num=True, hint="360 ni tomonlar soniga bo'ling.", e="360 : 6 = 60°."),
            dict(t='quiz', q="REPEAT 5 [FD 60 RT 72] buyrug'ida toshbaqa jami qancha yo'l bosadi?", o=['300', '360', '60', '72'], a=0, svg=logo_svg(segs5, 120),
                 e="Har aylanishda 60 qadam, 5 marta → 300. 360 — bu burilishlar yig'indisi."),
            dict(t='text', h="Robot ijrochisi", p="Robot katakli maydonda yuradi: **yuqoriga, pastga, chapga, o'ngga**, **bo'ya**. Shartlar: «o'ngda erkin», «pastda devor»… Devorga urilsa — xato. Qalin chiziq — devor.",
                 svg=robot_svg(fld, (1, 0))),
            dict(t='steps', h="Robotni yurgizamiz", p="Robot A2 katakda. Dastur:\n" + '\n'.join(robot_fmt(prog)), svg=robot_svg(fld, endp, painted), steps=[
                {'p': "A2: o'ngda erkin → bo'yaydi, B2 ga o'tadi"}, {'p': "B2: o'ngda erkin → bo'yaydi, C2 ga o'tadi"}, {'p': "C2: o'ngda erkin → bo'yaydi, D2 ga o'tadi"},
                {'p': "D2: o'ngda **devor** → sikl tugaydi, oxirgi «bo'ya» D2 ni bo'yaydi"}, {'p': "Natija: **4 ta katak** bo'yaldi, robot **D2** da.", 'ok': True}]),
            dict(t='order', h="Toshbaqa uchburchak chizadi", p="Muntazam uchburchak chizadigan dastur qismlarini tartiblang.",
                 items=['PD', 'REPEAT 3 [', 'FD 70', 'RT 120', ']'], e="Pero tushiriladi, keyin «oldinga + 120° burilish» juftligi 3 marta takrorlanadi. Tashqi burchak 120°, ichki burchak 60°."),
            dict(t='trap', h="Imtihon tuzog'i", wrong="Uchburchak uchun RT 60 (ichki burchak)", right="RT 120 — toshbaqa tashqi burchakka buriladi",
                 p="Toshbaqa burilish burchagi = 180° − ichki burchak. Uchburchak: 180 − 60 = 120."),
            dict(t='tf', h="Rostmi?", items=[["PU dan keyin FD 50 chiziq chizmaydi", True, "Pero ko'tarilgan — toshbaqa iz qoldirmaydi."],
                                              ["RT 90 va LT 270 bir xil burilish", True, "O'ngga 90° = chapga 270°."],
                                              ["REPEAT 3 [FD 50 RT 90] kvadrat chizadi", False, "3 tomon — yopilmagan shakl. Kvadratga 4 marta kerak."]]),
            dict(t='sum', h="Xulosa", list=["FD/BK — yurish, RT/LT — burilish, PU/PD — pero, REPEAT — takror.", "Muntazam n-burchak: RT 360/n; yulduz: jami 720°.",
                                             "Yo'l uzunligi = qadam × takrorlar soni.", "Robot: devorni sezadi, «toki … erkin» sikli devorga yetguncha yuradi."]),
        ])
