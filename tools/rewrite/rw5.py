from rwlib import R, C, M, S, tobase, run
from itertools import product, permutations
import math, re

v = [14, -9, 3, 22, 8]
R(394, "Excel: A1:A5 kataklarida mos ravishda 14, −9, 3, 22, 8 sonlari bor. =МАКС(A1:A5)−МИН(A1:A5) natijasi qancha?", max(v) - min(v), [13, 22, 38],
  "Eng katta 22, eng kichik −9: 22 − (−9) = 31.")
R(395, "Excel: A1 dagi butun son 5 ga bo'linishini tekshiruvchi formula qaysi?", "=ЕСЛИ(ОСТАТ(A1;5)=0;\"bo'linadi\";\"bo'linmaydi\")",
  ["=ЕСЛИ(ЦЕЛОЕ(A1/5)=0;\"bo'linadi\";\"bo'linmaydi\")", "=ЕСЛИ(ОСТАТ(A1;5)=1;\"bo'linadi\";\"bo'linmaydi\")", "=ЕСЛИ(A1/5=0;\"bo'linadi\";\"bo'linmaydi\")"],
  "Bo'linish qoldiq (ОСТАТ) nolga tengligi bilan tekshiriladi.")
R(396, "Excel: A2 da familiya, B2 da ism bor. Ularni orasida probel bilan bitta katakka birlashtiruvchi formula qaysi?", "=A2&\" \"&B2",
  ["=A2+\" \"+B2", "=СУММ(A2;B2)", "=A2:B2"], "& (yoki СЦЕПИТЬ) matnlarni birlashtiradi; + sonlar uchun.")


def shift(ref, dc, dr):
    m = re.fullmatch(r'(\$?)([A-Z]+)(\$?)(\d+)', ref)
    cabs, col, rabs, row = m.groups()
    n = 0
    for ch in col: n = n * 26 + ord(ch) - 64
    if not cabs: n += dc
    if not rabs: row = str(int(row) + dr)
    s = ''
    while n: n, r = divmod(n - 1, 26); s = chr(65 + r) + s
    return cabs + s + rabs + row


def copyf(f, src, dst):
    sc, sr = ord(src[0]) - 64, int(src[1:]); dc_, dr_ = ord(dst[0]) - 64, int(dst[1:])
    return re.sub(r'\$?[A-Z]+\$?\d+', lambda m: shift(m.group(0), dc_ - sc, dr_ - sr), f)


f = copyf("=B4*$D9", "C2", "F7")
R(397, "Excel: C2 katakda =B4*$D9 formulasi bor. U F7 katakka nusxalansa, formula qanday ko'rinishga keladi?", f, ["=E9*$G14", "=E9*$D9", "=B9*$D14"],
  "Ustun 3 taga, satr 5 taga siljiydi: B4 → E9; $D9 da ustun qotirilgan, satr o'zgaradi → $D14.")
R(398, "Excel: =ПСТР(\"Samarqand\";3;4) formulasi natijasi qanday?", "marq", ["Sama", "arqa", "mar"], "3-belgidan boshlab 4 ta belgi: «marq».")
f = copyf("=D5+F$3", "B8", "E12")
R(399, "Excel: B8 katakda =D5+F$3 formulasi bor. U E12 katakka nusxalansa, formula qanday bo'ladi?", f, ["=G9+I$7", "=G9+F$3", "=D9+I$3"],
  "Ustun +3, satr +4: D5 → G9; F$3 da faqat ustun o'zgaradi → I$3.")
f = copyf("=K7*$C$2-B$5", "E3", "G10")
R(400, "Excel: E3 katakda =K7*$C$2−B$5 formulasi bor. U G10 katakka nusxalansa, formula qanday bo'ladi? (minus belgisi '-')", f.replace('-', '−'),
  ["=M14*$C$2−D$12", "=M14*$E$9−D$5", "=K14*$C$2−B$5"], "Ustun +2, satr +7: K7 → M14; $C$2 o'zgarmaydi; B$5 → D$5.")
G1, H1, I1, J1, K1 = 2, -1, 4, 3, 5
# L1: =G1*$H1+I$1 → M1: =H1*$H1+J$1, N1: =I1*$H1+K$1
vals = {'G': 2, 'H': -1, 'I': 4, 'J': 3, 'K': 5, 'L': None}
M1 = vals['H'] * vals['H'] + vals['J']
N1 = vals['I'] * vals['H'] + vals['K']
R(401, "Excel: G1 = 2, H1 = −1, I1 = 4, J1 = 3, K1 = 5. L1 ga =G1*$H1+I$1 yozilib, M1 va N1 ga nusxalandi. =M1+N1 qiymati qancha?", M1 + N1, [M1 + N1 + 2, 9, 1],
  f"M1: =H1*$H1+J$1 = 1 + 3 = {M1}; N1: =I1*$H1+K$1 = −4 + 5 = {N1}; yig'indi {M1 + N1}.")
vals = [40, 85, 120, 15]
cnt = sum(1 for x in vals if x > 50)
w = "Kompyuter"
R(402, "Excel: A1 = 40, B1 = 85, A2 = 120, B2 = 15, C1 = 3, C2 = «Kompyuter». =ПСТР(C2;1+СЧЁТЕСЛИ(A1:B2;\">50\");C1) natijasi qanday?", w[cnt:cnt + 3],
  ["Kom", "pyu", "omp"], "СЧЁТЕСЛИ = 2 (85, 120); ПСТР 3-belgidan 3 ta: «mpy».")
R(403, "Excel: =СРЗНАЧ(B1:B4) qiymati 6 ga teng, B4 = 9. =СУММ(B1:B3) qiymati qancha?", 6 * 4 - 9, [6, 24, 18], "Yig'indi 6 · 4 = 24; 24 − 9 = 15.")
v = (49 ** 0.5 - 2 == 5) and (int(50 / 4) > 13)
R(404, "Excel: =И(КОРЕНЬ(49)−2=5; ЦЕЛОЕ(50/4)>13) natijasi qanday?", "ЛОЖЬ" if not v else "ИСТИНА", ["ИСТИНА" if not v else "ЛОЖЬ", "1", "#ЗНАЧ!"],
  "√49 − 2 = 5 (rost), ЦЕЛОЕ(12,5) = 12 > 13 (yolg'on); И — ikkalasi ham rost bo'lishi kerak: ЛОЖЬ.")
R(405, "Excel: =ДЛСТР(\"algoritm\")+СРЗНАЧ(4;10;7) natijasi qancha?", len("algoritm") + 7, [16, 22, 14], "«algoritm» — 8 belgi; o'rtacha (4 + 10 + 7) / 3 = 7; 8 + 7 = 15.")
R(406, "Excel: =ФАКТР(5) natijasi qancha?", math.factorial(5), [15, 25, 60], "5! = 1 · 2 · 3 · 4 · 5 = 120.")
res = "dastur"[0:3] + "-" + "lash"[-2:]
R(407, "Excel: =СЦЕПИТЬ(ЛЕВСИМВ(\"dastur\";3);\"-\";ПРАВСИМВ(\"lash\";2)) natijasi qanday?", res, ["das-la", "tur-sh", "das-lash"], "ЛЕВСИМВ 3 ta: «das»; ПРАВСИМВ 2 ta: «sh».")
v = math.isqrt(len("Toshkent") + len("Toshkent"[:1]))
R(408, "Excel: =КОРЕНЬ(ДЛСТР(\"Toshkent\")+ДЛСТР(ЛЕВСИМВ(\"Toshkent\";1))) natijasi qancha?", v, [9, 8, "Toshkent"], "8 + 1 = 9; √9 = 3.")
R(409, "Excel'da C3 dan E8 gacha bo'lgan to'rtburchak kataklar bloki qanday yoziladi?", "C3:E8", ["C3;E8", "C3-E8", "C3,E8"], "Diapazon ikki nuqta bilan yoziladi; ; va , alohida kataklarni sanaydi.")
R(410, "Excel: B2, C2, D2 dagi sonlarning o'rta arifmetigini topadigan to'g'ri formula qaysi?", "=СРЗНАЧ(B2:D2)", ["=СРЗНАЧ(B2+C2+D2)/3", "=(B2:D2)/3", "=СУММ(B2:D2)*3"],
  "СРЗНАЧ(B2:D2) to'g'ridan-to'g'ri o'rtachani beradi; birinchi variant natijani yana 3 ga bo'ladi.")
R(411, "Excel: A1 = 60, B1 = 30, C1 = 10. =СУММ(A1:C1)/B1*2 natijasi qancha?", "6,67",
  ["1,67", "5", "3,33"], "СУММ = 100; 100 / 30 = 3,33…; · 2 = 6,67.")
R(412, "Excel: A1 = 4, B1 = =A1−7, C1 = =5*ABS(B1−A1). C1 qiymati qancha?", 5 * abs((4 - 7) - 4), [-35, 15, 55], "B1 = −3; B1 − A1 = −7; |−7| = 7; 5 · 7 = 35.")
R(413, "Excel: =ПОДСТАВИТЬ(\"banan\";\"an\";\"o\") natijasi qanday?", "banan".replace("an", "o"), ["bono", "bano", "boan"], "Barcha «an» bo'laklari «o» ga almashtiriladi: b·an·an → b·o·o.")
f = copyf("=C2*$E$5", "B3", "G9")
R(414, "Excel: B3 dagi =C2*$E$5 formulasi G9 ga nusxalansa, qanday ko'rinishda bo'ladi?", f, ["=H8*$J$11", "=C8*$E$5", "=H2*$E$11"], "Ustun +5, satr +6: C2 → H8; $E$5 o'zgarmaydi.")
v = math.floor(-4.2) + max(7, 12, 9)
R(415, "Excel: =ЦЕЛОЕ(−4,2)+МАКС(7;12;9) natijasi qancha?", v, [8, 9, 16], "ЦЕЛОЕ eng yaqin kichik butun songa yaxlitlaydi: −5; −5 + 12 = 7.")
# 416 — mantiqiy masala
people = ["Dilnoza", "Kamola", "Nodira"]
sols = []
for p in permutations([3, 4, 5]):
    g = dict(zip(people, p))
    st = [g["Dilnoza"] == 5, g["Kamola"] != 3, g["Nodira"] == 4]
    if sum(st) == 1 and g["Dilnoza"] != 4:
        sols.append(g)
assert len(sols) == 1, sols
ans = ", ".join(f"{k} – {v}" for k, v in sols[0].items())
allp = [", ".join(f"{k} – {v}" for k, v in zip(people, p)) for p in permutations([3, 4, 5])]
R(416, "Dilnoza, Kamola va Nodira testdan 3, 4 va 5 ball olishdi (har biri har xil). Mulohazalardan faqat bittasi rost: «Dilnoza 5 oldi», «Kamola 3 olmadi», «Nodira 4 oldi». Dilnoza 4 olmagani ma'lum. Kim necha ball olgan?",
  ans, [x for x in allp if x != ans][:3], "Barcha variantlarni tekshirsak, faqat " + ans + " da aynan bitta mulohaza rost.")
c = sum(1 for p, q, r in product([0, 1], repeat=3) if not ((p and q) or (not r)))
R(417, "(p ∧ q) ∨ ¬r ifodaning rostlik jadvalidagi 8 satrdan nechtasida natija YOLG'ON?", c, [5, 2, 4], "Ifoda yolg'on: r = 1 va (p ∧ q) = 0 — 3 ta satr.")
A = ("XIV", 14); B = ("XL", 60); Cc = ("MCM", 1900); D = ("CD", 600)
def rom(s):
    v = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}; t = 0
    for i, ch in enumerate(s):
        t += -v[ch] if i + 1 < len(s) and v[s[i + 1]] > v[ch] else v[ch]
    return t
a, b, c_, d = [rom(x[0]) == x[1] for x in (A, B, Cc, D)]
val = (a and b) or (c_ and d)
R(418, "Mulohazalar: A = «XIV = 14», B = «XL = 60», C = «MCM = 1900», D = «CD = 600». (A ∧ B) ∨ (C ∧ D) ifodaning qiymati qanday?", "rost" if val else "yolg'on",
  ["rost" if not val else "yolg'on", "aniqlab bo'lmaydi", "ifoda xato"], "A rost, B yolg'on (XL = 40), C rost, D yolg'on (CD = 400): (R ∧ Y) ∨ (R ∧ Y) = yolg'on.")
R(419, "Qaysi mulohaza NOTO'G'RI?", "Ikkinchi avlod EHMlari elektron lampalar asosida qurilgan",
  ["Birinchi avlod EHMlari elektron lampalar asosida qurilgan", "Uchinchi avlod EHMlarida integral sxemalar qo'llangan", "To'rtinchi avlod EHMlari mikroprotsessorlarga asoslangan"],
  "Ikkinchi avlod — tranzistorlar; elektron lampalar birinchi avlodda edi.")
R(420, "Algoritm so'zi qaysi olim nomidan kelib chiqqan?", "Muhammad al-Xorazmiy", ["Abu Rayhon Beruniy", "Ibn Sino", "Mirzo Ulug'bek"], "Al-Xorazmiy nomining lotincha talqini «Algorithmi» dan.")
base = 9
nums = ['125', '388', '807']
assert max(max(int(ch) for ch in n) for n in nums) + 1 == base
s = sum(int(n, base) for n in nums)
R(421, "125, 388 va 807 sonlarini yozish mumkin bo'lgan eng kichik asosli sanoq sistemasida shu sonlar yig'indisini o'sha sistemada toping.",
  tobase(s, base), [tobase(s + 1, base), tobase(s, 10), tobase(s - 9, base)], f"Eng katta raqam 8 → asos 9. 125₉ + 388₉ + 807₉ = {s} = {tobase(s, base)}₉.")
n = 600
bits = math.ceil(math.log2(n))
R(422, "600 ta turli mahsulot ikkilik kod bilan, bir xil va eng kam bit sonidan foydalanib kodlandi. Ortib qolgan kodlar bilan yana nechta mahsulotni kodlash mumkin?", 2 ** bits - n,
  [412, 1024, 88], "600 uchun 10 bit kerak (2¹⁰ = 1024); 1024 − 600 = 424.")
best = next(x for x in range(1, 100000) if x % 6 == 0 and x % 7 == 0 and x % 10 == 0)
R(423, "O'nlik sanoq sistemasidagi son oltilik, yettilik va o'nlik sistemalarda yozilganda har safar 0 bilan tugaydi. Shunday eng kichik natural sonni toping.", best, [420, 60, 140],
  "Son 6, 7 va 10 ga bo'linishi kerak: EKUK(6, 7, 10) = 210.")
x, y, z = int('1023', 4), int('1201', 3), int('152', 6)
s = sum(v for v in (x, y, z) if v % 4 != 0)
R(424, "x = 1023₄, y = 1201₃, z = 152₆. Ulardan 4 ga karrali bo'lmaganlarining yig'indisini sakkizlik sistemada toping.", tobase(s, 8),
  [tobase(x + y + z, 8), tobase(s, 10), tobase(s + 8, 8)], f"x = {x}, y = {y}, z = {z}; 4 ga karrali bo'lmaganlar yig'indisi {s} = {tobase(s, 8)}₈.")
R(425, "Uzunligi 5 ta bitdan iborat ikkilik kod bilan nechta turli belgini kodlash mumkin?", "32 ta", ["5 ta", "10 ta", "25 ta"], "2⁵ = 32.")
v = bin(0x5C3)[2:]
R(426, "5C3₁₆ soni ikkilik sanoq sistemasiga o'tkazilganda unda nechta nol bo'ladi?", v.count('0'), [v.count('1'), 4, 7], f"5C3₁₆ = {v}₂ — {v.count('0')} ta nol.")
a, b = int('1010', 2), int('E', 16)
R(427, "To'g'ri to'rtburchakning tomonlari 1010₂ va E₁₆. Yuzasini sakkizlik sanoq sistemasida toping.", tobase(a * b, 8), [tobase(a * b, 16), "224", "142"],
  "1010₂ = 10, E₁₆ = 14; 10 · 14 = 140 = " + tobase(a * b, 8) + "₈.")
ax, ay = int('1010', 2), int('1100', 2)  # 10, 12
bx, by = int('16', 16), int('25', 8)  # 22, 21
dist = math.hypot(bx - ax, by - ay)
assert dist == int(dist)
R(428, "A(1010₂; 1100₂) va B(16₁₆; 25₈) nuqtalar orasidagi masofani sakkizlik sistemada toping.", tobase(int(dist), 8), ["15", "12", "21"],
  f"A(10; 12), B(22; 21): √(12² + 9²) = √225 = 15 = 17₈.")
target = 0xB4
cands = ['10110011', '11000001', '10101111', '11010100']
big = [str(i + 1) for i, c in enumerate(cands) if int(c, 2) > target]
R(429, "Ikkilik sonlardan qaysilari B4₁₆ dan katta?\n1) 10110011  2) 11000001  3) 10101111  4) 11010100", ", ".join(big), ["1, 2", "1, 3", "2, 3, 4"],
  "B4₁₆ = 180; sonlar: 179, 193, 175, 212 — kattalari 2 va 4.")
v = int('11', 2) + int('12', 3) * int('3', 4)
R(430, "11₂ + 12₃ · 3₄ ifoda qiymatini ikkilik sistemada toping.", tobase(v, 2), [tobase(v + 1, 2), tobase(v - 2, 2), "11011"], "11₂ = 3, 12₃ = 5, 3₄ = 3; 3 + 15 = 18 = 10010₂.")
t = int('52', 8); give = int('1010', 2)
z = t - 2 * give
R(431, "Akmalda 52₈ ta, Botirda bir nechta kitob bor edi. Akmal Botirga 1010₂ ta kitob berdi va kitoblari soni tenglashdi. Botirda boshida nechta kitob bo'lgan (o'n oltilik sistemada)?",
  tobase(z, 16), ["20", "2A", "22"], "52₈ = 42, 1010₂ = 10. Keyin Akmalda 32 ta; Botirda boshida 32 − 10 = 22 = 16₁₆.")
R(432, "O'n oltilik sistemada 5B + 3C ifodani hisoblang va javobni o'nlik sistemada yozing.", 0x5B + 0x3C, [0x5B + 0x3C - 1, 97, 161], "5B₁₆ = 91, 3C₁₆ = 60; 91 + 60 = 151.")
R(433, "6 + 7 = 15 tengligi qaysi sanoq sistemasida to'g'ri?", 8, [9, 7, 12], "6 + 7 = 13 = 1·b + 5 → b = 8.")
a, b = int('110101', 2), int('1011', 2)
R(434, "Ikkilik sonlar ko'paytmasini toping: 110101₂ · 1011₂", tobase(a * b, 2), [tobase(a * b + 2, 2), tobase(a + b, 2), tobase(a * b - 16, 2)], "53 · 11 = 583 = 1001000111₂.")
a, b = 0x2F, 0xA3
R(435, "O'n oltilik sonlar ko'paytmasini toping: 2F₁₆ · A3₁₆", tobase(a * b, 16), [tobase(a * b + 0x100, 16), tobase(a * b - 1, 16), "2F3A"], "47 · 163 = 7661 = 1DED₁₆.")
v = 0x3AF * 2
R(436, "3AF₁₆ sonini 2 ga ko'paytiring va natijani sakkizlik sistemada yozing.", tobase(v, 8), [tobase(0x3AF, 8), tobase(v + 2, 8), tobase(v, 16)], "3AF₁₆ = 943; 943 · 2 = 1886 = 3536₈.")
a, b = int('11', 7), int('24', 5)  # 8 va 14 -> yo'q; tanlaymiz
a, b = int('6', 10), int('11', 7)  # 6 va 8 -> 10
a, b = int('13', 5), int('10', 8)   # 8 va 8 -> no
a, b = int('100', 3), int('13', 9)  # 9 va 12 -> 15
assert math.hypot(a, b) == 15
R(437, "To'g'ri burchakli uchburchakning katetlari 100₃ va 13₉. Gipotenuzani o'n ikkilik sistemada toping.", tobase(15, 12), ["15", "11", "1A"], "100₃ = 9, 13₉ = 12; √(81 + 144) = 15 = 13₁₂.")
best = next(x for x in range(0x100, 0x1000) if bin(x)[2:].count('0') == 3)
R(438, "Ikkilik yozuvida aynan 3 ta nol bo'lgan eng kichik uch xonali o'n oltilik sonni toping.", tobase(best, 16), [x for x in ["100", "11F", "13F", "10F"] if x != tobase(best, 16)][:3],
  f"Uch xonali o'n oltilik son kamida 9 bit (1 0000 0000). Eng kichigi: {tobase(best, 16)}₁₆ = {bin(best)[2:]}₂ — aynan 3 ta nol.")
x = next(b for b in range(2, 17) if all(max(int(ch, 16) for ch in s) < b for s in ['3412', '2231', '10043']) and int('3412', b) + int('2231', b) == int('10043', b))
R(439, "3412ₓ + 2231ₓ = 10043ₓ tenglik qaysi sanoq sistemasida to'g'ri?", f"{x}-lik", [f"{x + 1}-lik", f"{x - 1}-lik", "8-lik"], f"Tekshiramiz: asos {x} da tenglik bajariladi.")
a, b = int('231', 8), int('47', 8)
R(440, "Sakkizlik sanoq sistemasidagi 231 va 47 sonlarini ko'paytiring (javob sakkizlikda).", tobase(a * b, 8), [tobase(a * b + 8, 8), tobase(a * b, 10), "13567"], f"231₈ = {a}, 47₈ = {b}; {a} · {b} = {a * b} = {tobase(a * b, 8)}₈.")
nums = [("1) 11010₂", int('11010', 2)), ("2) 33₈", int('33', 8)), ("3) 1C₁₆", int('1C', 16))]
order = sorted(nums, key=lambda t: -t[1])
ans = ", ".join(n[0][0] for n in order)
R(441, "Sonlarni kamayish tartibida joylashtiring: 1) 11010₂  2) 33₈  3) 1C₁₆", ans, [x for x in ["1, 2, 3", "3, 2, 1", "2, 1, 3", "1, 3, 2", "2, 3, 1"] if x != ans][:3],
  "11010₂ = 26, 33₈ = 27, 1C₁₆ = 28 → 3, 2, 1.")
R(442, "Kutubxonada 110010₂ ta kitob bor, ulardan 11101₂ tasi badiiy. Qolgan kitoblar soni nechta? (Hisoblashni ikkilik sistemada bajaring.)", tobase(50 - 29, 2), ["10111", "11001", "10011"],
  "110010₂ − 11101₂ = 50 − 29 = 21 = 10101₂.")
R(443, "2B,8₁₆ sonini ikkilik sanoq sistemasiga o'tkazing.", "101011,1", ["10101,1", "101011,01", "1010111"],
  "2 → 0010, B → 1011, 8 → 1000: 00101011,1000₂ = 101011,1₂ (boshidagi va oxiridagi nollar tushiriladi).")
bits_ok = max(b for b in range(1, 33) if 60 * 60 * 2 * 48000 * b / 8 <= 650 * 1024 * 1024)
R(444, "Hajmi 650 Mbayt bo'lgan diskka 1 soatlik stereo yozuv (diskretlash chastotasi 48 kHz) to'liq sig'ishi kerak. Kodlash chuqurligi eng ko'pi bilan necha bit bo'lishi mumkin?", bits_ok,
  [16, 24, 8], f"3600 · 2 · 48 000 = 345,6 mln namuna; 650 · 2²⁰ · 8 / 345,6 mln ≈ {650 * 1024 * 1024 * 8 / (3600 * 2 * 48000):.2f} → butun qismi {bits_ok} bit.")
mb, rate1, rate2 = 4500, 50, 100
# vaqtning yarmi 50 Mbit/s, yarmi 100 Mbit/s: o'rtacha 75 Mbit/s
t_min = mb * 8 / 75 / 60
R(445, "4500 Mbayt ma'lumot uzatildi: vaqtning yarmida tezlik 50 Mbit/s, qolgan yarmida 100 Mbit/s bo'ldi. Uzatish necha daqiqa davom etgan?", int(t_min), [6, 12, 10],
  "O'rtacha tezlik 75 Mbit/s; 4500 · 8 = 36 000 Mbit; 36 000 / 75 = 480 s = 8 daqiqa.")
need = math.ceil(4096 * 1024 / (1.44 * 1024 * 1024))
R(446, "Har bir o'quvchi haqidagi ma'lumot 1024 belgili satrda (1 belgi = 1 bayt) saqlanadi. 4096 o'quvchi ma'lumotini saqlash uchun 1,44 Mbaytli disketlardan eng kamida nechta kerak?", need, [2, 4, 5],
  "1024 · 4096 = 4 Mbayt; 4 / 1,44 ≈ 2,8 → 3 ta disket.")
C(447, "Python kodining natijasini aniqlang:", "print(-13 | 9)", ["9", "-13", "-5", "13"], "−13 = ...10011₂, 9 = 01001₂; YOKI: ...11011₂ = {out}.")
bits = math.ceil(math.log2(200))
kb = 256 * 128 * bits / 8 / 1024
R(448, "Har bir piksel 200 rangdan birida bo'lishi mumkin. 256 × 128 piksel tasvir xotirada necha Kbayt joy egallaydi?", int(kb), [int(kb) * 2, 25, 200], "200 rang uchun 8 bit kerak; 256 · 128 · 8 / 8 = 32 768 bayt = 32 Kbayt.")
bits = (150 * 1024 * 8) // (640 * 480)
R(449, "Kamera 640 × 480 piksel rasm oladi, rasm hajmi 150 Kbaytdan oshmasligi kerak. Palitradagi ranglarning eng ko'p soni qancha?", 2 ** bits, [2 ** (bits + 1), 2 ** (bits - 1), 150], "150 · 1024 · 8 / 307 200 = 4 bit → 2⁴ = 16 rang.")
sec = 640 * 480 * 8 / 51200
R(450, "51 200 bit/s tezlikli modem 256 rangli 640 × 480 piksel rasmni necha soniyada uzatadi?", int(sec), [int(sec) * 2, int(sec) // 2, 60], "256 rang = 8 bit; 640 · 480 · 8 = 2 457 600 bit; / 51 200 = 48 s.")
sec = 640 * 480 * 24 / 57600
R(451, "Modem 57 600 bit/s tezlikda ishlaydi. 2²⁴ rangli 640 × 480 piksel rastr tasvirni uzatish necha soniya davom etadi?", int(sec), [int(sec) + 32, 64, 96], "2²⁴ rang = 24 bit; 640 · 480 · 24 = 7 372 800 bit; / 57 600 = 128 s.")
bits = math.ceil(math.log2(12))
sec = 640 * 480 * bits / 38400
R(452, "Modem 38 400 bit/s tezlikda ishlaydi. 12 rangli 640 × 480 piksel tasvir (rang eng kam bit bilan kodlangan) necha soniyada uzatiladi?", int(sec), [int(sec) * 2, 24, 96], "12 rang uchun 4 bit; 640 · 480 · 4 = 1 228 800 bit; / 38 400 = 32 s.")
R(453, "Rastr tasvir ranglari soni 2²⁴ dan 16 ga kamaytirildi. Fayl hajmi necha marta kamaydi?", "6 marta", ["2 marta", "4 marta", "16 marta"], "24 bit → 4 bit: 24 / 4 = 6 marta.")
R(454, "CSS'da elementning fon rangini belgilash uchun qaysi xossa ishlatiladi?", "background-color", ["color", "font-color", "bgcolor-style"], "color — matn rangi; background-color — fon rangi.")
A, B, Cv = 5, 3, False
F1 = (A > B) and (not Cv)
F2 = (A < B) or Cv
R(455, "A = 5, B = 3, C = False. F1 = (A > B) AND (NOT C); F2 = (A < B) OR C. F1 va F2 qiymatlari qanday?", f"F1 = {F1}, F2 = {F2}",
  [f"F1 = {not F1}, F2 = {F2}", f"F1 = {F1}, F2 = {not F2}", f"F1 = {not F1}, F2 = {not F2}"], "5 > 3 rost, NOT False rost → F1 = True; 5 < 3 yolg'on, C yolg'on → F2 = False.")
R(456, "Ulanish tezligi 16 777 216 bit/s. 4 Mbayt axborot qancha vaqtda uzatiladi?", "2 soniyada", ["4 soniyada", "1 soniyada", "8 soniyada"], "4 Mbayt = 4 · 2²³ = 33 554 432 bit; / 16 777 216 = 2 s.")
R(457, "Qaysi veb-manzil (URL) to'g'ri yozilgan?", "https://www.edu.uz/news", ["https:/www.edu.uz", "www@edu.uz/news", "http//edu.uz"], "URL: protokol://domen/yo'l.")
R(458, "Kanal orqali 3 daqiqa davomida sekundiga 40 bayt tezlikda matn yuborildi (1 belgi = 1 bayt). Matnda nechta belgi bor?", "7200 ta", ["120 ta", "57 600 ta", "2400 ta"], "40 · 180 = 7200.")
v = 256000 * 30 // 8
R(459, "Ma'lumot uzatish tezligi 256 000 bit/s. 8 bitli kodlashdagi matnli fayl 30 soniyada uzatildi. Matnda nechta belgi bor?", v, [v * 8, v // 2, 32000], "256 000 · 30 = 7 680 000 bit; / 8 = 960 000 belgi.")
R(460, "Faylni o'z kompyuteringizdan serverga yoki Internetdagi xizmatga yuklash qanday ataladi?", "Upload", ["Download", "Install", "Backup"], "Upload — serverga yuborish; Download — serverdan olish.")
n = next(k for k in range(1, 20) if 4 ** k >= 200)
R(461, "Svetofor tipidagi chiroqlarning har biri to'rt holatdan birida (qizil, sariq, yashil, o'chiq) bo'ladi. 200 ta turli signal berish uchun eng kamida nechta chiroq kerak?", f"{n} ta",
  [f"{n + 1} ta", f"{n - 1} ta", "50 ta"], "4³ = 64 < 200, 4⁴ = 256 ≥ 200 → 4 ta.")
R(462, "Kompyuter o'chirilganda operativ xotiradagi (RAM) ma'lumotlarga nima bo'ladi?", "O'chib ketadi", ["Qattiq diskka avtomatik ko'chadi", "BIOS ga yoziladi", "O'zgarishsiz saqlanadi"], "RAM — energiyaga bog'liq (vaqtinchalik) xotira.")
R(463, "Yangi mavzuni boshlashdan oldin o'qituvchi o'quvchilarning mavjud bilimini aniqlash uchun qisqa kirish testi o'tkazdi va natijaga qarab guruhlarni tuzdi. Bu qanday faoliyat?",
  "Tashxis (diagnostika)", ["Bashorat", "Yakuniy nazorat", "Korreksiya"], "Boshlang'ich holatni aniqlash — tashxis.")
R(464, "O'quvchining chorak davomidagi natijalari asosida o'qituvchi uning yil oxirigacha qanday darajaga chiqishi mumkinligini taxmin qildi. Bu qanday faoliyat?",
  "Bashorat (prognozlash)", ["Tashxis", "Korreksiya", "Monitoring"], "Kelajakdagi natijani oldindan aniqlash — bashorat.")
R(465, "O'quv jarayonida aniqlangan kamchiliklarni bartaraf etishga qaratilgan, o'quvchiga qo'shimcha mashg'ulot va topshiriqlar berish qanday ataladi?", "Korreksiya",
  ["Tashxis", "Bashorat", "Attestatsiya"], "Korreksiya — tuzatish, kamchiliklarni bartaraf etish.")
R(466, "O'quvchilarga topshiriq: «Maktab uchun o'quvchilar davomatini hisoblaydigan oddiy Excel jadvali loyihasini o'zingiz ishlab chiqing.» Blum taksonomiyasining qaysi darajasi?",
  "Yaratish", ["Tahlil qilish", "Qo'llash", "Tushunish"], "Yangi mahsulotni mustaqil loyihalash — eng yuqori daraja, yaratish.")
R(467, "Dars boshida o'qituvchi «Kompyuterning asosiy qurilmalarini sanab bering» deb so'radi. Qaysi kognitiv daraja faollashtirilmoqda?", "Eslab qolish (bilish)",
  ["Tushunish", "Qo'llash", "Baholash"], "Avval o'rganilgan faktlarni eslash — bilish darajasi.")
R(468, "O'quvchilardan algoritm ta'rifini o'z so'zlari bilan, kundalik misol keltirib tushuntirish so'raldi. Bu Blum taksonomiyasining qaysi darajasi?", "Tushunish",
  ["Eslab qolish", "Qo'llash", "Yaratish"], "O'z so'zi bilan ifodalash va misol keltirish — tushunish.")
R(469, "«Ikki dasturdan qaysi biri maktab sayti uchun yaxshiroq? Tanlovingizni mezonlar asosida asoslang.» Bu topshiriq qaysi darajaga mos?", "Baholash",
  ["Tahlil qilish", "Tushunish", "Eslab qolish"], "Mezon asosida xulosa chiqarish va asoslash — baholash.")
R(470, "«O'rganilgan formuladan foydalanib, 1920 × 1080 piksel, 24 bitli tasvir hajmini hisoblang.» Bu topshiriq qaysi darajaga mos?", "Qo'llash",
  ["Eslab qolish", "Tahlil qilish", "Yaratish"], "Ma'lum formulani yangi ma'lumotlarga tatbiq etish — qo'llash.")
R(471, "O'qituvchi sikl mavzusini tushuntirgach, o'quvchilardan har bir misolda sikl necha marta bajarilishini izohlab berishni so'radi. Bu qaysi daraja?", "Tushunish",
  ["Eslab qolish", "Baholash", "Yaratish"], "Jarayonni izohlab berish — tushunish darajasi.")
R(472, "«Python va Scratch dasturlash tillarini o'xshash va farqli jihatlari bo'yicha taqqoslang.» Bu topshiriq qaysi darajani ifodalaydi?", "Tahlil qilish",
  ["Tushunish", "Eslab qolish", "Qo'llash"], "Qismlarga ajratib taqqoslash — tahlil.")
R(473, "O'quv yili oxirida butun kurs bo'yicha nazorat ishi o'tkazilib, natijasi bo'yicha yillik baho qo'yildi. Bu qaysi baholash turi?", "Summativ (yakuniy) baholash",
  ["Formativ baholash", "Diagnostik baholash", "O'zaro baholash"], "Davr yakunida natijani qayd etuvchi baholash — summativ.")
R(474, "Dars boshida o'qituvchi «Telefoningiz qanday qilib sizning yuzingizni taniydi?» degan savol bilan o'quvchilarning qiziqishini uyg'otdi. Bu 5E modelining qaysi bosqichi?",
  "Jalb qilish (Engage)", ["Izlanish (Explore)", "Tushuntirish (Explain)", "Baholash (Evaluate)"], "Qiziqish uyg'otuvchi savol — jalb qilish bosqichi.")
R(475, "O'quvchilar guruhlarda turli parollarni tekshiruvchi onlayn vosita bilan sinab, qaysi parol tezroq buzilishini kuzatib yozib bordi. Bu 5E modelining qaysi bosqichi?",
  "Izlanish (Explore)", ["Jalb qilish (Engage)", "Kengaytirish (Elaborate)", "Tushuntirish (Explain)"], "O'quvchilarning mustaqil tajriba va kuzatuvi — izlanish.")
R(476, "O'quvchilarning kuzatuvlariga tayanib, o'qituvchi parol uzunligi va belgilar xilma-xilligi kombinatsiyalar sonini qanday oshirishini tushuntirib berdi. Bu qaysi bosqich?",
  "Tushuntirish (Explain)", ["Izlanish (Explore)", "Baholash (Evaluate)", "Jalb qilish (Engage)"], "Ilmiy tushuntirish va atamalarni kiritish — explain.")
R(477, "O'qituvchi Excel formulalarini do'kon xaridlari, oilaviy byudjet kabi hayotiy misollar bilan bog'lab tushuntirdi. Qaysi didaktik tamoyil amalga oshirilmoqda?",
  "Nazariya va amaliyot birligi", ["Ilmiylik", "Tizimlilik", "Mustahkamlik"], "Bilimni hayotiy amaliyot bilan bog'lash — nazariya va amaliyot birligi tamoyili.")
R(478, "Sinf rahbari: «Bayram tadbirini o'zingiz tashkil qiling, men aralashmayman» dedi va natijani umuman nazorat qilmadi. Bu qaysi rahbarlik uslubi?", "Liberal uslub",
  ["Avtoritar uslub", "Demokratik uslub", "Gumanistik uslub"], "Nazoratsiz erkinlik berish — liberal (erkin) uslub.")
R(479, "Darsda uy vazifasi tekshirildi, yangi mavzu tushuntirildi, mustahkamlash mashqlari bajarildi va yangi uy vazifasi berildi. Bu qaysi dars turi?", "Aralash (kombinatsiyalashgan) dars",
  ["Yangi bilim beruvchi dars", "Nazorat darsi", "Takrorlash-umumlashtirish darsi"], "Bir darsda bir nechta didaktik maqsad — aralash dars.")
R(480, "Butun dars davomida o'quvchilar o'qituvchi bergan topshiriqlar asosida mustaqil ravishda Excel'da jadvallar tuzib, formulalar bilan ishlashni mashq qildi. Bu qaysi dars turi?",
  "Ko'nikma va malakalarni shakllantirish darsi", ["Yangi bilim beruvchi dars", "Nazorat darsi", "Kirish darsi"], "Asosiy vaqt mashq bajarishga sarflanadi.")
R(481, "O'qituvchi rekursiya tushunchasini matryoshka qo'g'irchog'i misolida oddiy va tushunarli qilib izohladi. Qaysi qobiliyat namoyon bo'ldi?", "Didaktik qobiliyat",
  ["Perseptiv qobiliyat", "Tashkilotchilik qobiliyati", "Kommunikativ qobiliyat"], "Murakkabni oddiy qilib tushuntira olish — didaktik qobiliyat.")
R(482, "Informatika o'qituvchisi har bir o'quvchining o'zlashtirish sur'atini hisobga olib, unga mos murakkablikdagi topshiriq beradi va natijada barcha o'quvchilar maqsadga erishadi. Kasb standartining qaysi sohasi?",
  "Ta'lim samaradorligini ta'minlash", ["O'quv jarayonini rejalashtirish", "Hamkasblar va ota-onalar bilan hamkorlik", "O'z-o'zini rivojlantirish va kasbiy o'sish"],
  "Har bir o'quvchining natijaga erishishini ta'minlash — ta'lim samaradorligi sohasi.")
R(483, "O'qituvchi o'quvchilarning nigohi va o'tirish holatiga qarab, ular charchaganini sezdi va darsga qisqa harakatli mashq qo'shdi. Muloqotning qaysi tomoni namoyon bo'ldi?",
  "Perseptiv tomon", ["Kommunikativ tomon", "Interaktiv tomon", "Verbal tomon"], "Suhbatdoshni idrok etish va tushunish — perseptiv tomon.")
R(484, "O'qituvchi har bir atamani to'g'ri ishlatadi va uning ma'nosini aniq ta'rif bilan beradi, ortiqcha noaniq so'zlarsiz gapiradi. Nutqning qaysi sifati?", "Aniqlik",
  ["Ifodalilik", "Boylik", "Jo'shqinlik"], "Atamalarni to'g'ri va aniq qo'llash — nutqning aniqligi.")
R(485, "O'qituvchi fikrlarini «avval — keyin — shuning uchun» tarzida sabab-oqibat zanjiri bilan bog'lab bayon qiladi. Nutqning qaysi sifati?", "Mantiqiylik",
  ["Aniqlik", "Sofligi", "Ifodaliligi"], "Fikrlar izchil va bog'liq bo'lishi — mantiqiylik.")
R(486, "O'qituvchi malaka oshirish kursida o'qib, o'rganganlari asosida o'zining yillik rivojlanish rejasini tuzdi. Kasb standartining qaysi sohasi?", "O'z-o'zini rivojlantirish va kasbiy o'sish",
  ["Ta'lim samaradorligini ta'minlash", "O'zlashtirishni baholash va qayta aloqa", "Hamkasblar va ota-onalar bilan hamkorlik"], "Kasbiy o'sish rejasini tuzish — o'z-o'zini rivojlantirish sohasi.")
R(487, "Sinf rahbari o'quvchining odatdagidan jim o'tirishi va darsga qiziqmay qolganini payqab, sababini bilish uchun alohida suhbatlashdi. Qaysi qobiliyat namoyon bo'ldi?", "Perseptiv qobiliyat",
  ["Didaktik qobiliyat", "Akademik qobiliyat", "Konstruktiv qobiliyat"], "O'quvchining ichki holatini sezish — perseptiv qobiliyat.")
R(488, "O'qituvchi yangi sinf bilan birinchi uchrashuvda har bir o'quvchi bilan tezda til topishib, iliq va ishonchli muloqot o'rnatdi. Qaysi qobiliyat?", "Kommunikativ qobiliyat",
  ["Perseptiv qobiliyat", "Akademik qobiliyat", "Tashkilotchilik qobiliyati"], "Muloqot o'rnatish va ishonch qozonish — kommunikativ qobiliyat.")
R(489, "O'qituvchi har darsdan keyin o'z rejasi qanday bajarilgani va qayerda qiynalganini daftariga yozib, keyingi darsga xulosa chiqaradi. Bu qaysi refleksiya turi?", "Shaxsiy refleksiya",
  ["Kooperativ refleksiya", "Kommunikativ refleksiya", "Jamoaviy refleksiya"], "O'z faoliyatini mustaqil tahlil qilish — shaxsiy refleksiya.")
R(490, "Ochiq darsdan so'ng metodbirlashma a'zolari birgalikda darsning kuchli va zaif tomonlarini muhokama qilib, umumiy xulosa chiqardi. Bu qaysi refleksiya turi?", "Kooperativ refleksiya",
  ["Shaxsiy refleksiya", "Intellektual refleksiya", "Hissiy refleksiya"], "Hamkorlikdagi birgalikdagi tahlil — kooperativ refleksiya.")
R(491, "Dars oxirida o'qituvchi «Bugun nimani o'rgandim? Nima qiyin bo'ldi?» degan savollar bilan o'quvchilardan qisqa yozma javob oldi. Bu darsning qaysi bosqichi?", "Refleksiya",
  ["Motivatsiya", "Aktualizatsiya", "Yangi mavzu bayoni"], "O'quvchilarning o'z o'rganishini tahlil qilishi — refleksiya.")
R(492, "Tadqiqotchi o'quvchilarning ekranda ishlash tezligini maxsus jihozlangan xonada, shovqin va yorug'likni nazorat qilib, asboblar yordamida o'lchadi. Qaysi tadqiqot usuli?", "Laboratoriya tajribasi",
  ["Tabiiy tajriba", "Anketa so'rovi", "Suhbat"], "Sun'iy, nazorat qilinadigan sharoitdagi tajriba — laboratoriya tajribasi.")
R(493, "O'qituvchi proyektor orqali ekranda kompyuterni qismlarga ajratib, har bir qismni ko'rsatib berdi; o'quvchilar kuzatdi. Qaysi metod?", "Namoyish (demonstratsiya)",
  ["Laboratoriya ishi", "Mashq", "Hikoya"], "O'qituvchi ko'rsatadi, o'quvchilar kuzatadi — namoyish.")
R(494, "O'qituvchi bir nechta misollarni (2, 4, 8, 16 ning ikkilik yozuvi) ko'rib chiqib, o'quvchilar bilan birga «2 ning darajalari ikkilikda 1 va nollardan iborat» degan umumiy qoidaga keldi. Qaysi mantiqiy usul?",
  "Induktiv", ["Deduktiv", "Analogiya", "Loyiha"], "Xususiy misollardan umumiy xulosaga — induksiya.")
R(495, "Dars boshida o'qituvchi birinchi kompyuter dasturchisi Ada Lavleys hayotidan qiziqarli voqeani so'zlab berdi, so'ng mavzuga o'tdi. Qaysi metoddan foydalanildi?", "Hikoya",
  ["Suhbat", "Namoyish", "Mashq"], "Voqeani jonli bayon qilish — hikoya metodi.")
R(496, "O'qituvchi sinfni ikkiga bo'lib, «Maktabda telefon taqiqlanishi kerakmi?» mavzusida har bir guruh o'z pozitsiyasini dalillar bilan himoya qiladigan munozara uyushtirdi. Qaysi usul?",
  "Debat (bahs-munozara)", ["Aqliy hujum", "Klaster", "Insert"], "Ikki tomonning dalillar bilan tortishuvi — debat.")
R(497, "O'quvchilarga real vaziyat berildi: «Maktab kompyuter xonasida virus tarqaldi. Nima qilasiz?» Guruhlar vaziyatni tahlil qilib, yechim ishlab chiqdi va taqdim etdi. Qaysi metod?",
  "Keys-stadi (case study)", ["Aqliy hujum", "Debat", "Klaster"], "Real vaziyatni tahlil qilib yechim topish — keys-stadi.")
R(498, "O'qituvchi «Sizningcha, nima uchun Wi‑Fi devor ortida sekinlashadi?» deb so'radi va o'quvchilarning taxminlarini yo'naltiruvchi savollar bilan to'g'ri javobga olib keldi. Qaysi metod?",
  "Evristik suhbat", ["Hikoya", "Namoyish", "Ma'ruza"], "Yo'naltiruvchi savollar orqali o'quvchini mustaqil xulosaga olib kelish — evristik suhbat.")
R(499, "O'qituvchi bir o'quvchining xatosini hazil bilan to'g'irladi, boshqasini esa xijolat qilmaslik uchun keyinroq alohida tushuntirdi. Qaysi fazilat namoyon bo'ldi?", "Pedagogik takt",
  ["Pedagogik texnika", "Avtoritar uslub", "Akademik qobiliyat"], "Vaziyat va shaxsga mos, me'yorni saqlagan muomala — pedagogik takt.")
