from rwlib import R, C, M, S, tobase, run
from itertools import product
import ipaddress, math

INTRO = "Python kodining natijasini aniqlang:"
# 177 — Excel: IF + ROUND + AVERAGE + yangi jadval
rows = {"Rahimova": (95, 88, 91, "14.02.2026"), "Sobirov": (84, 90, 79, "03.11.2026")}
res = []
for k, (a, b, c, dt) in rows.items():
    avg = round((a + b + c) / 3)
    res.append(f"{k.upper()}-{avg}-{int(dt[3:5])}" if avg >= 85 else "Talabga javob bermaydi")
R(177, """Excel jadvali:
A2 = Rahimova, B2 = 95, C2 = 88, D2 = 91, E2 = 14.02.2026
A3 = Sobirov,  B3 = 84, C3 = 90, D3 = 79, E3 = 03.11.2026
F2 katakka formula yozilib, F3 ga nusxalandi:
=IF(ROUND(AVERAGE(B2:D2);0)>=85; UPPER(A2)&"-"&ROUND(AVERAGE(B2:D2);0)&"-"&MONTH(E2); "Talabga javob bermaydi")
F2 va F3 da nima chiqadi?""", "; ".join(res),
  ["RAHIMOVA-91-14; SOBIROV-84-3", "Rahimova-91-2; Talabga javob bermaydi", "RAHIMOVA-91-2; SOBIROV-84-11"],
  "Rahimova: (95+88+91)/3 = 91,3 → 91 ≥ 85 → RAHIMOVA-91-2 (fevral). Sobirov: (84+90+79)/3 = 84,3 → 84 < 85.")
v = sum(3 ** k for k in range(1, 5))
R(178, "Uchta belgi (·, −, ×) yordamida uzunligi 1 dan 4 gacha bo'lgan nechta turli kod yozish mumkin?", v, [81, 3 ** 4 + 3, 64],
  "3¹ + 3² + 3³ + 3⁴ = 3 + 9 + 27 + 81 = 120.")
R(179, "Firibgar o'zini bank xodimi deb tanishtirib, telefon orqali qo'ng'iroq qildi va kartaga kelgan SMS-kodni aytishni so'radi. Bu qaysi turdagi hujum?",
  "Vishing (ovozli fishing)", ["Farming", "DDoS", "Spam"], "Telefon qo'ng'irog'i orqali aldab ma'lumot olish — vishing (voice phishing).")
C(180, INTRO, """a = 9
b = 4
if a < 5 and b > 2:
    print("A")
if a == b * 2:
    print("B")
elif a > 8 or b == 0:
    print("C")
    print("D")
else:
    print("E")""", ["C", "A\nC\nD", "B\nD", "E"], "a < 5 yolg'on; a == 8 yolg'on; a > 8 rost → C va D chiqadi.")
# 181 — rostlik jadvali bo'yicha formula
cands = {"(A ⋀ D) ⋁ (B ⋀ C)": lambda a, b, c, d: (a and d) or (b and c),
         "(A ⋁ D) ⋀ (B ⋁ C)": lambda a, b, c, d: (a or d) and (b or c),
         "(A ⋀ B) ⋁ (C ⋀ D)": lambda a, b, c, d: (a and b) or (c and d),
         "(A ⋁ B) ⋀ (C ⋁ D)": lambda a, b, c, d: (a or b) and (c or d)}
rowsT = [(1, 0, 0, 1), (0, 1, 1, 0), (1, 1, 0, 0), (0, 1, 0, 1)]
want = [cands["(A ⋀ D) ⋁ (B ⋀ C)"](*r) for r in rowsT]
match = [k for k, f in cands.items() if [bool(f(*r)) for r in rowsT] == [bool(w) for w in want]]
assert match == ["(A ⋀ D) ⋁ (B ⋀ C)"], match
tbl = "\n".join(f"A={r[0]}, B={r[1]}, C={r[2]}, D={r[3]} → X={int(bool(w))}" for r, w in zip(rowsT, want))
R(181, "Rostlik jadvalining bir qismi berilgan. X uchun mos ifodani toping.\n" + tbl, match[0], [k for k in cands if k != match[0]],
  "Har bir satrni tekshiramiz: faqat (A ⋀ D) ⋁ (B ⋀ C) to'rttala satrga mos keladi.")
kb = 512 * 256 * 8 // 8 // 1024
R(182, "512 × 256 o'lchamli, 256 xil rangli tasvir hajmini Kbaytda toping.", kb, [kb * 2, kb // 8, 64], "256 rang = 8 bit; 512 · 256 · 8 / 8 = 131 072 bayt = 128 Kbayt.")
R(183, """JavaScript kodining natijasini aniqlang:
let k = 1, s = 0, n = 2;
while (n < 20) {
  n += k * 2;
  if (n % 3 === 0) { s += n; k += 1; }
  else { s -= 1; }
}
console.log(n, s, k);""", "20 22 3", ["20 21 3", "18 22 3", "22 20 4"], "")
# 183 javobini JS mantiqini Pythonda takrorlab tekshiramiz
k, s, n = 1, 0, 2
while n < 20:
    n += k * 2
    if n % 3 == 0:
        s += n; k += 1
    else:
        s -= 1
import rwlib
it = rwlib.ITEMS.pop()
ans = f"{n} {s} {k}"
wr = [w for w in ["20 21 3", "18 22 3", "22 20 4", "21 22 3"] if w != ans][:3]
R(183, it['q'], ans, wr, f"n = 4 (s = −1), 6 (s = 5, k = 2), 10 (s = 4), 14 (s = 3), 18 (s = 21, k = 3), 24 (s = 45, k = 4); n ≥ 20 — sikl tugaydi: {ans}.")
R(184, "Elektron pochtaga «Hisobingiz bloklandi, havolaga o'tib parolni kiriting» degan, bankning soxta sahifasiga olib boruvchi xat keldi. Bu qaysi tahdid?",
  "Fishing", ["Spam (oddiy reklama)", "DDoS", "Troyan dastur"], "Soxta sahifa orqali login va parolni o'g'irlash — fishing.")
M(185, "Fayl qidirish so'rovlarini natijasi bilan moslashtiring.", ["*.docx", "hisobot*", "?.txt", "*2026*"],
  ["Barcha Word hujjatlari", "Nomi «hisobot» bilan boshlanuvchi fayllar", "Nomi bitta belgidan iborat .txt fayllar", "Nomida «2026» qatnashgan fayllar"],
  "* — istalgan sondagi belgilar, ? — aynan bitta belgi.")
R(186, "Mulohazalarni baholang:\n1) MAN — bir shahar hududidagi tarmoq.\n2) LAN — qit'alarni birlashtiruvchi global tarmoq.\n3) Bluetooth — qisqa masofadagi simsiz aloqa texnologiyasi.",
  "Rost, Yolg'on, Rost", ["Yolg'on, Rost, Rost", "Rost, Rost, Yolg'on", "Yolg'on, Yolg'on, Rost"],
  "MAN — shahar tarmog'i (rost); LAN — lokal tarmoq, global emas (yolg'on); Bluetooth — qisqa masofa (rost).")
R(187, "Quyidagilardan qaysilari kompyuterning tizim bloki ichida joylashadi?\n1) Protsessor\n2) Skaner\n3) Operativ xotira (RAM)\n4) Proyektor\n5) Videokarta",
  "1, 3, 5", ["1, 2, 3", "2, 4, 5", "1, 3, 4"], "Protsessor, RAM va videokarta ona plataga o'rnatiladi; skaner va proyektor — tashqi qurilmalar.")
R(188, "Tasvirning har bir pikseli qizil, yashil va ko'k tashkil etuvchilar bilan kodlanadi. Qizil va yashil uchun 6 bitdan ajratilgan. 16 × 16 piksel tasvir 512 bayt joy egallasa, ko'k tashkil etuvchiga necha bit ajratilgan?",
  512 * 8 // 256 - 12, [6, 16, 8], "512 · 8 / 256 = 16 bit har piksel uchun; 16 − 6 − 6 = 4 bit.")
M(189, "Ma'lumot uzatish usullarini ta'riflari bilan moslashtiring.", ["Kanallar kommutatsiyasi", "Paketlar kommutatsiyasi", "Xabarlar kommutatsiyasi"],
  ["Uzatish davomida ikki tomon o'rtasida ajratilgan doimiy yo'l ochiladi", "Ma'lumot kichik bo'laklarga bo'linib, turli yo'llar orqali yuboriladi va qabul qiluvchida yig'iladi",
   "Butun xabar oraliq tugunda saqlanib, keyin navbatdagi tugunga uzatiladi"], "Telefon aloqasi — kanal; Internet — paket; eski telegraf/pochta tizimlari — xabar kommutatsiyasi.")
R(190, """HTML jadval kodi:
<table border="1">
  <tr><th rowspan="2">Fan</th><th colspan="2">Chorak</th></tr>
  <tr><th>I</th><th>II</th></tr>
  <tr><td>Informatika</td><td>5</td><td>4</td></tr>
</table>
Qaysi fikr NOTO'G'RI?""", "colspan=\"2\" «Chorak» katagini ikki satrga cho'zadi",
  ["rowspan=\"2\" «Fan» katagini ikki satrga cho'zadi", "Jadvalda 3 ta ustun bor", "Ikkinchi satrda faqat 2 ta katak yozilgan"],
  "colspan ustunlarni (gorizontal), rowspan satrlarni (vertikal) birlashtiradi. «Chorak» ikki ustunni egallaydi, ikki satrni emas.")
R(344, "Axborot texnologiyasi deganda nima tushuniladi?", "Axborotni yig'ish, saqlash, qayta ishlash va uzatish usullari hamda vositalari majmui",
  ["Faqat kompyuter qurilmalari to'plami", "Internetdagi barcha saytlar ro'yxati", "Dasturlash tillari yig'indisi"],
  "Axborot texnologiyasi — axborot bilan ishlashning usul va vositalari majmui.")
R(345, "Axborot 16 Kbit/s tezlikda 4 daqiqa davomida uzatildi (1 Kbit = 1024 bit). Uzatilgan axborot hajmi necha Kbayt?",
  16 * 240 // 8, [3840, 960, 240], "16 · 240 = 3840 Kbit; 3840 / 8 = 480 Kbayt.")
kb = 800 * 600 * 8 // 8 // 1024
R(346, "800 × 600 o'lchamli tasvir 256 rangli palitrada saqlangan. Hajmi taxminan necha Kbayt?", f"{kb} Kbayt",
  [f"{kb * 2} Kbayt", f"{kb // 2} Kbayt", "3 Mbayt"], "256 rang = 8 bit = 1 bayt; 800 · 600 = 480 000 bayt ≈ 468 Kbayt.")
R(347, "Photoshop'da belgilangan sohani yangi qatlamga nusxalash uchun qaysi tugmalar ishlatiladi?", "Ctrl+J", ["Ctrl+E", "Ctrl+G", "Ctrl+L"],
  "Ctrl+J — qatlamga nusxalash; Ctrl+E — qatlamlarni birlashtirish; Ctrl+G — guruhlash; Ctrl+L — Levels.")
R(348, "Bosmaxona (poligrafiya) uchun tayyorlanadigan tasvirlarda qaysi rang modeli ishlatiladi?", "CMYK", ["RGB", "HEX", "Grayscale (faqat)"],
  "Ekran — RGB (yorug'lik), bosma — CMYK (bo'yoqlar).")
R(349, "Dasturlashni bilmasdan sayt sahifalari va kontentini tayyor shablonlar orqali boshqarish imkonini beruvchi tizim qanday ataladi?",
  "CMS (kontentni boshqarish tizimi)", ["DBMS (MBBT)", "IDE", "DNS"], "WordPress, Joomla — CMS misollari.")
R(350, "CMS (masalan, WordPress) asosida sayt yaratishning kamchiligi qaysi?", "Nostandart funksiyalarni qo'shish qiyin va plaginlar xavfsizligini doim kuzatish kerak",
  ["Sayt juda sekin yaratiladi", "Dizayn umuman o'zgartirilmaydi", "Kontentni faqat dasturchi qo'sha oladi"], "CMS tez va qulay, lekin shablon cheklovlari va xavfsizlik yangilanishlari muammo bo'ladi.")
R(351, "Har safar kirishda yangidan yaratiladigan va faqat bir marta yaroqli bo'lgan parol qanday ataladi?", "Bir martalik (dinamik) parol",
  ["Statik parol", "Login", "PIN-kodning nusxasi"], "OTP — One-Time Password, bir martalik parol.")
R(352, "Nizoli vaziyatda o'qituvchi o'quvchini aniq dalillar va misollar keltirib, xotirjam ohangda o'z qarorining to'g'riligiga ishontirdi. Nizoni hal qilishning qaysi usuli qo'llangan?",
  "Ishontirish", ["Majburlash", "Chetlab o'tish", "Kechiktirish"], "Dalillar va ishonchli muloqot orqali fikrni qabul qildirish — ishontirish usuli.")
R(353, "Quyidagilardan qaysilari Windows'da fayl atributi hisoblanadi?\n1) Yashirin\n2) Fayl hajmi\n3) Faqat o'qish uchun\n4) Arxivli\n5) Muallif ismi",
  "1, 3, 4", ["1, 2, 5", "2, 3, 4", "1, 2, 3, 4, 5"], "Atributlar — yashirin, faqat o'qish uchun, arxivli, tizimli; hajm va muallif — fayl xossalari.")
R(354, "Windows'da qaysi fayl nomi ruxsat etilgan?", "hisobot_2026 (1).docx", ["hisobot:2026.docx", "hisobot?.docx", "hisobot<2026>.docx"],
  "Fayl nomida \\ / : * ? \" < > | belgilari ishlatilmaydi.")
R(355, "Qaysi qatorda faqat audio fayl kengaytmalari berilgan?", ".mp3, .wav, .flac, .ogg", [".mp3, .avi, .wav, .flac", ".mp4, .mkv, .ogg, .wav", ".wav, .png, .mp3, .aac"],
  ".avi, .mp4, .mkv — video; .png — rasm.")
R(356, ".xlsx kengaytmali fayl ustida sichqonchaning chap tugmasi ikki marta bosilsa odatda nima bo'ladi?", "Microsoft Excel ochilib, fayl unga yuklanadi",
  ["Fayl o'chiriladi", "Fayl nomi o'zgartirish rejimiga o'tadi", "Word ochiladi"], "Fayl kengaytmasiga bog'langan dastur ishga tushadi — .xlsx uchun Excel.")
R(357, "PowerPoint'da taqdimotni video fayl sifatida saqlash qaysi menyu orqali bajariladi?", "Fayl → Eksport → Video yaratish",
  ["Qo'yish → Video", "Ko'rinish → Slaydlar saralovchisi", "Animatsiya → Effektlar"], "Export → Create a Video taqdimotni .mp4 ga aylantiradi.")
R(358, "HTML'da boshqa sahifaga giperhavola qo'yish tegi qaysi?", "<a href=\"sahifa.html\">", ["<img src=\"sahifa.html\">", "<link href=\"sahifa.html\">", "<href a=\"sahifa.html\">"],
  "<a href> — havola; <img src> — rasm; <link> — CSS kabi resurslarni ulash.")
R(359, "Word: jadvalning bitta ustuni to'liq belgilangan va BACKSPACE bosildi. Nima bo'ladi?", "Ustun butunlay o'chiriladi",
  ["Faqat ustundagi matn o'chadi", "Yangi ustun qo'shiladi", "Hech narsa bo'lmaydi"], "Backspace belgilangan satr/ustunni o'chiradi; Delete faqat mazmunni tozalaydi.")
R(360, "Word: joriy vaqtni maydon sifatida qo'yish uchun qaysi tugmalar ishlatiladi?", "Alt+Shift+T", ["Alt+Shift+D", "Ctrl+Shift+T", "Alt+Ctrl+T"],
  "Alt+Shift+T — vaqt; Alt+Shift+D — sana.")
R(361, "Word: avtomatik almashtirish yoqilgan bo'lsa, (c) yozilganda qaysi belgi hosil bo'ladi?", "©", ["®", "™", "¢"], "(c) → ©, (r) → ®, (tm) → ™.")
R(362, "Word'da € (yevro) belgisini qo'yish uchun qaysi tugmalar ishlatiladi?", "Ctrl+Alt+E", ["Ctrl+Alt+R", "Ctrl+Alt+T", "Ctrl+Shift+E"],
  "Ctrl+Alt+E — €; Ctrl+Alt+R — ®; Ctrl+Alt+T — ™.")
R(363, "Mulohazalarni baholang.\nAli: «Word'da Ctrl+E matnni markazga tekislaydi.»\nVali: «Word'da Ctrl+J matnni ikki tomonga tekislaydi.»\nSoli: «Word'da Ctrl+R matnni chapga tekislaydi.»",
  "Ali — rost, Vali — rost, Soli — yolg'on", ["Ali — rost, Vali — yolg'on, Soli — rost", "Hammasi rost", "Ali — yolg'on, Vali — rost, Soli — yolg'on"],
  "Ctrl+E — markaz, Ctrl+J — kenglik bo'yicha, Ctrl+R — o'ngga (chapga Ctrl+L).")
R(364, "Mantiqiy qo'shish va mantiqiy inkor amallarining boshqa nomlari qaysi?", "Dizyunksiya va inversiya", ["Konyunksiya va inversiya", "Implikatsiya va ekvivalensiya", "Konyunksiya va dizyunksiya"],
  "Qo'shish (OR) — dizyunksiya, ko'paytirish (AND) — konyunksiya, inkor (NOT) — inversiya.")
# 365 — mantiqiy masala: yechimni qidirib topamiz
people, fruits = ["Aziz", "Bobur", "Jasur"], ["olma", "nok", "behi"]
from itertools import permutations
sols = []
for p in permutations(fruits):
    g = dict(zip(people, p))
    st = [g["Aziz"] == "nok", g["Bobur"] != "olma", g["Jasur"] == "olma"]
    if sum(st) == 1 and g["Jasur"] != "behi":
        sols.append(g)
assert len(sols) == 1, sols
g = sols[0]
ans = ", ".join(f"{k} – {v}" for k, v in g.items())
allp = [", ".join(f"{k} – {v}" for k, v in zip(people, p)) for p in permutations(fruits)]
R(365, "Aziz, Bobur va Jasur olma, nok va behini bittadan bo'lib olishdi. Quyidagi mulohazalardan faqat bittasi rost: «Aziz nok oldi», «Bobur olma olmadi», «Jasur olma oldi». Jasur behi olmagani ma'lum. Kim qaysi mevani olgan?",
  ans, [x for x in allp if x != ans][:3], "Har bir variantni tekshiramiz: faqat " + ans + " holatida aynan bitta mulohaza rost bo'ladi.")
R(366, "3074₈ sonini ikkilik sanoq sistemasiga o'tkazing.", tobase(0o3074, 2), ["11000111110", "11001111100", "110001111"],
  "Har bir sakkizlik raqam 3 bitga: 3 → 011, 0 → 000, 7 → 111, 4 → 100 ⇒ 11000111100₂.")
word = "Kod"
code = "".join(format(ord(c), '08b') for c in word)
R(367, "«Kod» so'zi ASCII jadvali bo'yicha (har belgi 8 bit) kodlangan. Uning ikkilik kodini toping. (K = 75, o = 111, d = 100)",
  code, ["".join(format(ord(c), '08b') for c in "kod"), "".join(format(ord(c), '08b') for c in "Kot"), "".join(format(ord(c), '08b') for c in "Kod")[::-1]],
  "75 = 01001011, 111 = 01101111, 100 = 01100100.")
bits = "10101100000100000001111111111110"
ip = ".".join(str(int(bits[i:i + 8], 2)) for i in range(0, 32, 8))
R(368, "32 bitli manzilni nuqtali o'nlik ko'rinishda yozing: " + bits, ip, ["172.16.15.254", "172.32.31.254", "192.16.31.254"],
  "Sakkiz bitdan: 10101100 = 172, 00010000 = 16, 00011111 = 31, 11111110 = 254.")
R(369, "Word: avtomatik almashtirishda (tm) yozilsa qaysi belgi hosil bo'ladi?", "™", ["®", "©", "℠"], "(tm) → ™.")
R(370, "Natijasi «10;7;4;1;» bo'ladigan kodni toping.", "for n in range(10, 0, -3): print(n, end=';')",
  ["for n in range(10, 1, -3): print(n, end=';')", "for n in range(10, 0, -2): print(n, end=';')", "for n in range(1, 11, 3): print(n, end=';')"],
  "range(10, 0, -3) → 10, 7, 4, 1. range(10, 1, -3) 1 ni bermaydi, chunki chegara kirmaydi.")
R(371, "Qaysi qatorda faqat ijtimoiy tarmoqlar va messenjerlar berilgan?", "Telegram, Instagram, LinkedIn, TikTok", ["Telegram, Excel, Instagram, TikTok", "LinkedIn, Python, Facebook, X", "Instagram, Photoshop, Telegram, YouTube"],
  "Excel, Python, Photoshop — dasturlar, ijtimoiy tarmoq emas.")
C(372, INTRO, """a = []
for i in range(10, 20):
    for j in range(2, i):
        if i % j == 0:
            break
    else:
        a.append(i)
print(a)""", ["[11, 13, 15, 17, 19]", "[10, 12, 14, 16, 18]", "[11, 13, 17]"], "for ... else: else bloki break bo'lmaganda bajariladi — ya'ni tub sonlar: {out}.")
C(373, INTRO, """mevalar = ['olma', 'NOK', 'Uzum']
for m in mevalar:
    print(m.title(), end=' ')""", ["olma nok uzum", "OLMA NOK UZUM", "Olma NOK Uzum"], "title() birinchi harfni katta, qolganini kichik qiladi: {out}.")
C(374, INTRO, """s = "karimov"
b = "Ali"
print(b + s[4:] + " " + s[:4])""", ["Alimov kari", "Alikarimov", "Ali mov kari", "Alimovkari"], "s[4:] = 'mov', s[:4] = 'kari': {out}.")
R(375, "n = 27 bo'lsa, quyidagilardan qaysi biri «3 ga karrali» deb to'g'ri chiqaradi?", "if n % 3 == 0: print('3 ga karrali')",
  ["if n // 3 == 0: print('3 ga karrali')", "if n % 3 != 0: print('3 ga karrali')", "if n / 3 == 0: print('3 ga karrali')"], "Bo'linishni qoldiq (%) bilan tekshiramiz: 27 % 3 == 0.")
C(376, INTRO, """n = "TOSHKENT shahri"
print(n.capitalize())""", ["TOSHKENT shahri", "Toshkent Shahri", "TOSHKENT SHAHRI"], "capitalize() faqat birinchi harfni katta, qolganlarini kichik qiladi: {out}.")
R(377, "n natural sonining barcha juft bo'luvchilarini chiqaruvchi kod qaysi?", "for x in range(2, n + 1, 2):\n    if n % x == 0: print(x)",
  ["for x in range(2, n, 2):\n    if n // x == 0: print(x)", "for x in range(1, n + 1):\n    if x % 2 == 0: print(x)", "for x in range(2, n + 1, 2):\n    if x % n == 0: print(x)"],
  "Juft sonlar 2 qadam bilan olinadi va n % x == 0 bo'linishni tekshiradi; n ham kirishi uchun chegara n + 1.")
R(378, "Python'da qaysi o'zgaruvchi nomlari to'g'ri?\n1) _summa  2) 3sinf  3) sinf_3  4) ism-familiya  5) SoniA  6) for",
  "1, 3, 5", ["1, 2, 3", "3, 4, 5", "1, 3, 5, 6"], "Nom raqam bilan boshlanmaydi, '-' bo'lmaydi va kalit so'z (for) bo'la olmaydi.")
C(379, INTRO, """a = "Python Dasturlash"
print(a.lower())""", ["PYTHON DASTURLASH", "Python dasturlash", "python Dasturlash"], "lower() barcha harflarni kichik qiladi: {out}.")
R(380, "Natijasi «t» bo'ladigan kodni toping.", 'a = "Toshkent"\nprint(a[-1])', ['a = "Toshkent"\nprint(a[0])', 'a = "Toshkent"\nprint(a[:1])', 'a = "Toshkent"\nprint(a[7:8].upper())'],
  "a[-1] — oxirgi belgi 't'; a[0] va a[:1] — 'T'; upper() — 'T'.")
C(381, INTRO, """a = {1, 3, 5, 7}
b = {3, 4, 5, 6}
print(sorted(a & b))""", ["[1, 3, 4, 5, 6, 7]", "[1, 7]", "[4, 6]"], "& — kesishma, ikkala to'plamda ham bor elementlar: {out}.")
C(382, INTRO, """a = {2, 4, 6}
a.add(4)
a.add(8)
print(len(a))""", ["5", "3", "2"], "To'plamda takroriy element bo'lmaydi: 4 qo'shilmaydi, 8 qo'shiladi — {out} ta.")
C(383, INTRO, """lst = [10, 20, 30, 40, 50, 60]
del lst[1:5:2]
print(lst)""", ["[10, 50, 60]", "[10, 20, 30, 40, 50, 60]", "[10, 60]"], "lst[1:5:2] — 1 va 3-indekslar (20 va 40) o'chiriladi: {out}.")
C(384, INTRO, """a = ['C', 'Java', 'Python', 'Go']
print(a[-3])""", ["Python", "Go", "C"], "Manfiy indeks oxiridan sanaladi: -1 Go, -2 Python, -3 {out}.")
R(385, "n ta yulduzchani (*) bitta qatorda chiqaruvchi kodni toping (n klaviaturadan kiritiladi).", "print('*' * n)",
  ["print('*' + n)", "print(n * '*' * n)", "for i in range(n - 1): print('*', end='')"], "Satrni songa ko'paytirish uni takrorlaydi; range(n − 1) bitta kam chiqaradi.")
R(386, "Kompaniyaning ijtimoiy tarmoqlardagi sahifalarini yuritib, kontent rejalashtiradigan va auditoriya bilan ishlaydigan mutaxassis kim?",
  "SMM mutaxassisi", ["SEO mutaxassisi", "Tizim administratori", "Testlovchi (QA)"], "SMM — Social Media Marketing; SEO — qidiruv tizimlarida optimallashtirish.")
net = ipaddress.ip_network('172.20.9.77/255.255.255.224', strict=False)
R(387, "IP-manzil 172.20.9.77, niqob 255.255.255.224. Tarmoq manzilini toping.", str(net.network_address), ["172.20.9.32", "172.20.9.96", "172.20.9.0"],
  "224 — bloklar 32 talik: 64–95. Tarmoq manzili 172.20.9.64.")
v = format((-300) & 0xFFFF, '016b')
R(388, "Butun son 2 baytda qo'shimcha kodda saqlanadi. −300 sonining ichki ko'rinishida nechta nol bor?", v.count('0'), [v.count('1'), 4, 9],
  f"300 = 0000000100101100₂; teskari va +1: {v}. Nollar soni {v.count('0')} ta.")
R(389, "Ikki matndagi belgilar soni bir xil. Birinchisi 8 belgili, ikkinchisi 64 belgili alifboda yozilgan. Ikkinchi matndagi axborot miqdori birinchisidan necha marta ko'p?",
  "2 marta", ["8 marta", "4 marta", "Teng"], "8 = 2³ → 3 bit, 64 = 2⁶ → 6 bit: 6 / 3 = 2 marta.")
v = 200 * 5 * 60 * 3
R(390, "O'quvchi daqiqasiga 200 so'z o'qiydi, bir so'z o'rtacha 5 belgi (1 belgi = 1 bayt). 3 soat to'xtovsiz o'qisa, necha bayt matnni ko'zdan kechiradi?",
  v, [v // 60, v * 8, 36000], "200 · 5 = 1000 bayt/daqiqa; 3 soat = 180 daqiqa; 1000 · 180 = 180 000 bayt.")
R(391, "0,5 Kbayt xotirada 1024 ta belgidan iborat matn saqlangan. Matn necha belgili alifboda yozilgan?", 16, [32, 256, 4],
  "0,5 · 1024 · 8 = 4096 bit; 4096 / 1024 = 4 bit har belgi; 2⁴ = 16.")
vals = [-6 + 3 * k for k in range(10)]
v = sum(vals) / 10 * 4
R(392, "Excel: A1 = −6, B1 = −3. Ikkalasi belgilanib, to'ldirish markeri bilan J1 gacha tortildi. =СРЗНАЧ(A1:J1)*4 natijasini toping.", int(v), [42, 15, 21],
  "Qiymatlar −6, −3, 0, …, 21; o'rtacha (−6 + 21) / 2 = 7,5; 7,5 · 4 = 30.")
vals = [-3 + 2 * k for k in range(8)]
v = sum(vals) / 8 + 3
R(393, "Excel: A1 = −3, A2 = −1. Ikkalasi belgilanib, A8 gacha tortildi. =СРЗНАЧ(A1:A8)+3 natijasini toping.", int(v), [int(v) + 2, 4, 11],
  f"Qiymatlar −3, −1, 1, …, 11; o'rtacha (−3 + 11) / 2 = 4; 4 + 3 = {int(v)}.")
