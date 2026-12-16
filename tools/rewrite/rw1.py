from rwlib import R, C, M, S, tobase
from itertools import product

# ---------- Pedagogika (0–14)
R(0, "O'qituvchi o'quvchining yuz ifodasi va o'tirishidan uning mavzuni tushunmayotganini yoki zerikkanini tez payqaydi. Bu qaysi qobiliyatning namoyon bo'lishi?",
  "Perseptiv qobiliyat (pedagogik kuzatuvchanlik)", ["Tashkilotchilik qobiliyati", "Konstruktiv qobiliyat", "Nutq qobiliyati"],
  "Perseptiv qobiliyat — o'quvchining ichki holatini tashqi belgilaridan anglash, ya'ni pedagogik kuzatuvchanlik.")
R(1, "O'qituvchi bir hafta davomida har darsdan keyin kundalik yuritib, qaysi usul ishlamaganini va nima sababdan ekanini yozib bordi. Bu o'z-o'zini rivojlantirishning qaysi bosqichi?",
  "O'z faoliyatini tahlil qilish", ["Maqsad qo'yish", "Rejalashtirish", "Natijani baholash"],
  "O'z darslarini kuzatib, kamchilik sabablarini aniqlash — o'z faoliyatini tahlil qilish (refleksiya) bosqichi; reja va maqsad undan keyin tuziladi.")
R(2, "O'quvchilar muammolarini o'qituvchiga ishonch bilan aytishadi; u esa ularni sabr bilan tinglab, o'z fikrini ham ochiq bildiradi. O'qituvchining qaysi xislati namoyon bo'lmoqda?",
  "Samimiylik va ochiqlik", ["Talabchanlik", "Hissiy turg'unlik", "Mustaqillik"],
  "Ishonchga asoslangan, ochiq va samimiy muloqot dilkashlikning asosiy belgisi.")
R(3, "O'qituvchi yangi mavzuni sxema va misollar yordamida bosqichma-bosqich, mantiqiy tartibda tushuntirib, har bosqichdan so'ng tushunganlikni tekshirdi. Bu pedagogik muloqotning qaysi uslubi?",
  "Didaktik uslub", ["Avtoritar uslub", "Liberal uslub", "Rasmiy-byurokratik uslub"],
  "Bilim berishga yo'naltirilgan, tizimli va tushuntiruvchi muloqot didaktik uslub deb ataladi.")
R(4, "O'quvchilar o'rgangan formulalaridan foydalanib, maktab tadbiri uchun xarajatlar jadvalini Excelda tuzdi va jami summani hisobladi. Blum taksonomiyasining qaysi darajasi tekshirilmoqda?",
  "Qo'llash", ["Eslab qolish", "Tushunish", "Baholash"],
  "O'rganilgan bilimni yangi, hayotiy vaziyatda ishlatish — qo'llash darajasi.")
R(5, "O'quvchilar uch hafta davomida guruhda maktab sayti uchun «Kutubxona yangiliklari» bo'limini rejalashtirdi, yaratdi va ota-onalar oldida taqdim etdi. Qaysi metod qo'llangan?",
  "Loyiha metodi", ["Laboratoriya metodi", "Didaktik o'yin", "Suhbat metodi"],
  "Uzoq muddatli, real mahsulot bilan yakunlanadigan va taqdimot qilinadigan guruh ishi — loyiha metodi.")
R(6, "O'quvchilardan diagrammadagi ma'lumotlarni o'z so'zlari bilan tushuntirib berish so'raldi. Blum taksonomiyasining qaysi darajasi tekshirilmoqda?",
  "Tushunish", ["Eslab qolish", "Tahlil qilish", "Yaratish"],
  "Ma'lumotni talqin qilish va o'z so'zi bilan ifodalash — tushunish darajasi.")
R(7, "Informatika haftaligini o'tkazish uchun o'qituvchi o'quvchilarning qiziqishiga qarab vazifalarni taqsimladi, vaqt jadvalini tuzdi va har bosqich ijrosini nazorat qildi. Qaysi qobiliyat ustun?",
  "Tashkilotchilik qobiliyati", ["Kommunikativ qobiliyat", "Didaktik qobiliyat", "Perseptiv qobiliyat"],
  "Ishni rejalashtirish, vazifalarni taqsimlash va nazorat qilish — tashkilotchilik qobiliyati.")
R(8, "Dars kutilgandek o'tmagach, o'qituvchi o'z harakatlarini qayta ko'rib chiqdi va keyingi darsda boshqa usulni tanladi. Bu refleksiyaning qaysi turi?",
  "Shaxsiy (kasbiy) refleksiya", ["Kommunikativ refleksiya", "Jamoaviy refleksiya", "Hissiy refleksiya"],
  "O'qituvchining o'z faoliyatini tahlil qilib, xulosa chiqarishi shaxsiy (kasbiy) refleksiya hisoblanadi.")
R(9, "Algoritm mavzusini tushuntirish uchun o'qituvchi o'quvchilarni «robot» va «dasturchi» rollariga bo'lib, sinfda buyruqlar o'yinini o'ylab topdi. O'qituvchining qaysi sifati namoyon bo'ldi?",
  "Pedagogik kreativlik", ["Pedagogik refleksiya", "Empatiya", "Talabchanlik"],
  "Mavzuni tushuntirish uchun yangi, noodatiy usul o'ylab topish — pedagogik kreativlik.")
R(10, "Tartib buzgan o'quvchini o'qituvchi sinf oldida tanqid qilmay, darsdan keyin alohida suhbatlashdi. Bu yondashuvning eng to'g'ri asosi qaysi?",
  "O'quvchining jamoadagi obro'si va o'qituvchiga ishonchini saqlash",
  ["Darsni tezroq tugatish", "O'quvchining bilimini tekshirishdan qochish", "Tartib qoidalarini bekor qilish"],
  "Shaxsga hurmat tamoyili: tanbeh yakkama-yakka berilsa, o'quvchining g'ururi va ishonchi saqlanadi.")
R(11, "O'qituvchi jadvalni formatlash usullarini ekranda ko'rsatdi, so'ng o'quvchilar har biri o'z kompyuterida shu amallarni bajarib, mustaqil topshiriq ishladi. Asosan qaysi metod qo'llangan?",
  "Amaliy metod", ["Og'zaki metod", "Muammoli bayon", "Loyiha metodi"],
  "Ko'nikma o'quvchilarning o'zi amal bajarishi orqali shakllanadi — amaliy metod (namoyish undan oldin keladi).")
R(12, "O'quvchilar guruhlarda turli kabel va Wi‑Fi ulanishlarida fayl yuklash tezligini o'lchab, natijalarni jadvalga yozdi va xulosa chiqardi. Qaysi metod qo'llangan?",
  "Laboratoriya metodi", ["Ko'rgazmali metod", "Og'zaki metod", "Didaktik o'yin"],
  "Asbob-uskuna bilan o'lchash, kuzatish va natijani tahlil qilish — laboratoriya metodi.")
R(13, "Ilgari bo'lmagan, original va takrorlanmas natija yaratishga qaratilgan faoliyat qanday ataladi?",
  "Ijodkorlik", ["Iste'dod", "Zehn", "Malaka"],
  "Ijodkorlik — yangi va original mahsulot yaratish faoliyati; iste'dod va zehn — qobiliyat darajalari.")
R(14, "O'qituvchi har bir o'quvchini adolatli baholaydi, ularning qadr-qimmatini hurmat qiladi va o'zaro mehr-oqibatga undaydi. Pedagogik madaniyatning qaysi turi namoyon bo'lmoqda?",
  "Axloqiy madaniyat", ["Nutq madaniyati", "Estetik madaniyat", "Axborot madaniyati"],
  "Adolat, hurmat va mehr-oqibat — axloqiy (ma'naviy) madaniyat belgilari.")

# ---------- Ofis
v = 3 + (10 - 1) * 4
R(15, "Excel: A1 = 3, B1 = 7. A1:B1 belgilanib, to'ldirish markeri bilan o'ngga Z1 gacha tortildi (arifmetik progressiya davom etadi). J1 katakdagi qiymat qancha?",
  v, [v + 4, v - 4, 30], "Qadam 7 − 3 = 4. J — 10-ustun: 3 + 9·4 = 39.")
R(16, "Word: kursor abzasning eng boshida turibdi. Shu abzasni oldingi abzas bilan birlashtirish uchun qaysi tugma bosiladi?",
  "BACKSPACE", ["DELETE", "ENTER", "TAB"],
  "Backspace kursordan oldingi belgini — oldingi abzas oxiridagi abzas belgisini — o'chiradi va abzaslar birlashadi.")
digits = sum(len(bin(k)) - 2 for k in range(1, 16))
R(17, "Ikkilik sanoq sistemasida 1 dan 15 gacha bo'lgan barcha sonlar ketma-ket, orasida bo'sh joysiz yozildi. Jami nechta raqam yozilgan?",
  digits, [45, 60, 32], "1 (1 raqam), 2–3 (2·2), 4–7 (4·3), 8–15 (8·4): 1 + 4 + 12 + 32 = 49.")
C(18, "Dastur natijasini aniqlang:", """x = 2
a = -3
b = 6
if a < 0:
    if b > 5:
        x = x * 3
    elif b > 0:
        x = x + 1
else:
    x = x - 1
print(x)""", ["3", "1", "7", "2"], "a < 0 va b > 5, shuning uchun x = 2·3 = {out}.")
C(19, "Dastur natijasini aniqlang:", """x = 41
while x < 60:
    x += 7
print(x)""", ["55", "60", "41", "61"], "41 → 48 → 55 → 62; 62 < 60 shart bajarilmaydi, natija {out}.")
R(20, "Quyidagilardan qaysi biri «bilim» tushunchasiga eng mos keladi?",
  "Inson faoliyati natijasida to'plangan, tizimlashtirilgan va amalda qo'llash mumkin bo'lgan axborot",
  ["Har qanday tasodifiy belgilar ketma-ketligi", "Faqat qog'ozga yozilgan axborot", "Kompyuter xotirasidagi barcha fayllar"],
  "Bilim — tekshirilgan, tartiblangan va qo'llanadigan axborot; shunchaki ma'lumot yoki fayl emas.")
A, B = True, False
val = (A or not A) and (B or A)
R(21, "A = ROST, B = YOLG'ON bo'lsa, (A OR NOT A) AND (B OR A) ifodaning qiymati nima?",
  "ROST" if val else "YOLG'ON", ["YOLG'ON" if val else "ROST", "Aniqlab bo'lmaydi", "Ifoda xato yozilgan"],
  "A OR NOT A har doim ROST; B OR A = ROST; ROST AND ROST = ROST.")
R(22, "Tabiat, jamiyat va tafakkur qonuniyatlarini ifodalovchi, tekshirilgan va tizimlashtirilgan axborot qanday ataladi?",
  "Ilmiy axborot", ["Kundalik axborot", "Reklama axboroti", "Shaxsiy axborot"],
  "Ilmiy axborot ob'ektiv qonuniyatlarni aks ettiradi va tekshirish mumkin bo'ladi.")
C(23, "Python kodining natijasini aniqlang:", """x = 50 // 6 % 3 ** 2 + 17 % 5
print(x)""", ["10", "4", "1", "12"], "50 // 6 = 8; 3 ** 2 = 9; 8 % 9 = 8; 17 % 5 = 2; 8 + 2 = {out}.")
R(24, "Quyidagilardan qaysi biri Internetga ulanish texnologiyasi EMAS?",
  "HDMI", ["ADSL", "Wi‑Fi", "4G LTE"], "HDMI — tasvir va ovozni monitorga uzatish interfeysi; qolganlari Internetga ulanish usullari.")
R(25, "Qaysi xizmat asosan foto va qisqa videolar e'lon qilishga yo'naltirilgan ijtimoiy tarmoq?",
  "Instagram", ["LinkedIn", "Wikipedia", "Gmail"], "Instagram — rasm va qisqa video almashish tarmog'i; LinkedIn — kasbiy tarmoq.")
w, h = 5 / 2.5 * 300, 10 / 2.5 * 300
size = int(w * h * 4 / 8)
R(26, "16 rangli tasvir o'lchami 5 × 10 sm, ruxsat 300 dpi (1 dyuym = 2,5 sm). Tasvir hajmi necha bayt?",
  size, [size * 2, size // 4, 720000 * 16], "600 × 1200 = 720 000 piksel; 16 rang = 4 bit; 720 000 · 4 / 8 = 360 000 bayt.")
R(27, "Word: jadvalning bitta satri to'liq belgilangan va DELETE bosildi. Nima bo'ladi?",
  "Satrdagi matn o'chadi, satrning o'zi qoladi", ["Satr butunlay o'chadi", "Butun jadval o'chadi", "Jadval matnga aylanadi"],
  "Delete faqat mazmunni tozalaydi; satrni o'chirish uchun Backspace yoki «Satrni o'chirish» buyrug'i kerak.")
R(28, "Kurslar yaratish, topshiriq va testlar berish hamda o'zlashtirishni kuzatish uchun mo'ljallangan ochiq kodli o'quv platformasi (LMS) qaysi?",
  "Moodle", ["Zoom", "Canva", "Telegram"], "Moodle — ochiq kodli o'quv boshqaruv tizimi (LMS).")
R(29, "«Provayder» deganda nima tushuniladi?",
  "Foydalanuvchilarga Internetga ulanish xizmatini ko'rsatuvchi tashkilot",
  ["Veb-sahifalarni ko'rish dasturi", "Sayt manzili (domen)", "Elektron pochta qutisi"],
  "Internet provayderi (ISP) foydalanuvchini Internetga ulaydi.")
d1, d2 = 6 - (-16), -8 - 4
R(30, "Excel: A1 = 6, A2 = −8, B1 = −16, B2 = 4. D1 katakka =A1−B1 yozilib, D2 ga nusxalandi. D1 + D2 qancha?",
  d1 + d2, [34, -10, 22], "D1 = 6 − (−16) = 22; D2 = A2 − B2 = −8 − 4 = −12; 22 + (−12) = 10.")
v = 0x1A + 0o77 - 0b101101
R(31, "Hisoblang va javobni o'nlik sanoq sistemasida yozing: 1A₁₆ + 77₈ − 101101₂", v, [v + 2, v - 6, 64],
  "1A₁₆ = 26, 77₈ = 63, 101101₂ = 45; 26 + 63 − 45 = 44.")
R(32, "Python: ikki o'zgaruvchi xotiradagi aynan bitta obyektga ishora qilishini qaysi operator tekshiradi?",
  "is", ["==", "in", "not"], "== qiymatlarni, is esa obyektning o'zini (id) taqqoslaydi.")
C(33, "Python kodining natijasini aniqlang:", """a = [5, 6, 7, 8, 9, 10]
a[1::2] = [0, 0, 0]
print(a)""", ["[0, 0, 0, 8, 9, 10]", "[5, 0, 7, 0, 9, 0, 0]", "[5, 6, 7, 8, 9, 10]"],
  "a[1::2] — 1, 3, 5-indekslar; ular 0 bilan almashtiriladi: {out}.")
R(34, "Tarmoqdagi shubhali faollikni real vaqtda kuzatib, hujum belgilarini aniqlovchi tizim qanday ataladi?",
  "IDS (hujumlarni aniqlash tizimi)", ["DNS", "DHCP", "NAT"], "IDS — Intrusion Detection System; DNS nomlarni, DHCP manzillarni, NAT manzil tarjimasini boshqaradi.")
n = 6
R(35, "Tarmoqdagi 6 ta kompyuterning har biri qolgan har biri bilan alohida kabel orqali to'g'ridan-to'g'ri ulanmoqda (to'liq bog'langan topologiya). Nechta kabel kerak?",
  n * (n - 1) // 2, [30, 6, 12], "Har juft bir marta ulanadi: 6 · 5 / 2 = 15.")
kb = 16 * 48000 * 120 // 8 // 1024
R(36, "Mono audio yozuv: kodlash chuqurligi 16 bit, diskretlash chastotasi 48 000 Hz, davomiyligi 2 daqiqa. Fayl hajmi necha Kbayt?",
  kb, [kb * 2, kb // 2, 90000], "16 · 48 000 · 120 / 8 = 11 520 000 bayt = 11 250 Kbayt.")
kb = 1024 * 768 * 4 // 8 // 1024
R(37, "1024 × 768 o'lchamli tasvir 16 xil rangda. Uning axborot hajmi qancha?",
  f"{kb} Kbayt", [f"{kb * 2} Kbayt", "3 Mbayt", f"{kb // 4} Kbayt"], "16 rang = 4 bit; 1024 · 768 · 4 / 8 = 393 216 bayt = 384 Kbayt.")
v = 2 + (11 - 1) * 3
R(38, "Excel: A1 = 2, B1 = 5. A1:B1 belgilanib, to'ldirish markeri bilan o'ngga K1 gacha tortildi. K1 dagi qiymat qancha?",
  v, [v + 3, 30, 29], "Qadam 3; K — 11-ustun: 2 + 10·3 = 32.")
vals = [10, 25, 40, 55]
cnt = sum(1 for x in vals if x > 20)
word = "Informatika"
res = word[cnt:cnt + 3]
R(39, "Excel: A1 = 10, B1 = 25, A2 = 40, B2 = 55, C2 = «Informatika». =ПСТР(C2; СЧЁТЕСЛИ(A1:B2;\">20\")+1; 3) formulasi natijasi qanday?",
  res, ["for", "Inf", "rma"], "СЧЁТЕСЛИ = 3 (25, 40, 55); ПСТР «Informatika» dan 4-belgidan 3 ta belgi: «orm».")
best = max(x for x in range(0, 100) if x >= 8 and not x >= 13)
R(40, "(X >= 8) AND NOT (X >= 13) ifoda ROST bo'ladigan eng katta butun X ni toping.", best, [13, 8, 14],
  "X ≥ 8 va X < 13 — eng kattasi 12.")
c = sum(1 for a, b, cc in product([0, 1], repeat=3) if ((not a and not b) or not cc))
R(41, "NOT A AND NOT B OR NOT C ifodaning rostlik jadvalidagi 8 satrdan nechtasida natija ROST?", c, [4, 6, 1],
  "NOT C rost bo'lgan 4 satr + (A=0, B=0, C=1) satri = 5.")
c = sum(1 for a, b, cc in product([0, 1], repeat=3) if ((a or b) and not cc))
R(42, "(A OR B) AND NOT C ifodaning rostlik jadvalidagi 8 satrdan nechtasida natija ROST?", c, [6, 4, 2],
  "C = 0 bo'lishi kerak va A, B dan kamida bittasi 1: 3 ta satr.")
R(43, "B7D₁₆ sonini sakkizlik sanoq sistemasiga o'tkazing.", tobase(0xB7D, 8), ["5675", "7535", "5557"],
  "B7D₁₆ = 1011 0111 1101₂ → uchtadan: 101 101 111 101 = 5575₈.")
R(44, "O'qituvchi chorak bahosini uchlik sanoq sistemasida 11 deb yozdi. Bu o'nlik sistemada qaysi baho?", 4, [11, 3, 5],
  "11₃ = 1·3 + 1 = 4.")
v = 0o174 + 0b110010 * 0x5 - 0x1F4
R(45, "Hisoblang va javobni o'nlik sanoq sistemasida yozing: 174₈ + 110010₂ · 5₁₆ − 1F4₁₆", v, [v + 10, v - 25, 124],
  "174₈ = 124, 110010₂ = 50, 1F4₁₆ = 500; 124 + 50·5 − 500 = −126.")
R(46, "47 + 35 = 104 tengligi qaysi sanoq sistemasida to'g'ri?", 8, [9, 7, 12],
  "b asosda: (4b + 7) + (3b + 5) = b² + 4 → b² − 7b − 8 = 0 → b = 8. Tekshiruv: 39 + 29 = 68 = 104₈.")
R(47, """Python dasturi nima ish bajaradi?
a = int(input())
c = 0
for i in range(1, a + 1):
    if a % i == 0:
        c += 1
print(c)""", "a sonining natural bo'luvchilari sonini topadi",
  ["a sonining natural bo'luvchilari yig'indisini topadi", "a tub son ekanini tekshiradi", "1 dan a gacha sonlar yig'indisini topadi"],
  "Har bir bo'luvchi topilganda hisoblagich 1 ga oshadi — natija bo'luvchilar soni.")
C(48, "Python kodining natijasini aniqlang:", """a = ['ab', 'cd', 'e']
print('*'.join(a))""", ["*ab*cd*e", "a*b*c*d*e", "ab cd e"], "join ro'yxat elementlari orasiga '*' qo'yadi: {out}.")
C(49, "Python kodining natijasini aniqlang:", """n = [1, 2, 3]
for i in n:
    if i < 3:
        n.append(i + 2)
print(n)""", ["[1, 2, 3, 3, 4, 5]", "[1, 2, 3]", "[1, 2, 3, 3, 4, 5, 5]"],
  "Sikl ro'yxat kengayganda ham davom etadi: 1→3, 2→4 qo'shiladi; 3, 3, 4 uchun shart bajarilmaydi; natija {out}.")
C(50, "Python kodining natijasini aniqlang:", """oy = ['yan', 'fev', 'mar', 'apr', 'may']
print(oy[1:4])""", ["['yan', 'fev', 'mar']", "['fev', 'mar', 'apr', 'may']", "['fev', 'mar']"],
  "Kesim 1-indeksdan boshlanib, 4-indeksgacha (4 kirmaydi): {out}.")
R(51, "Python random modulining qaysi funksiyasi [a; b] oralig'idagi (ikkala chegara ham kiradi) tasodifiy butun sonni qaytaradi?",
  "randint(a, b)", ["random()", "shuffle(a, b)", "seed(a, b)"], "random() — [0; 1) oralig'idagi haqiqiy son; randint(a, b) — butun son.")
C(52, "Python kodining natijasini aniqlang:", """a = 7
b = 13
print(a << 2, b << 1)""", ["14 52", "3 6", "56 52"], "<< n — 2ⁿ ga ko'paytirish: 7·4 = 28, 13·2 = 26.")
C(53, "Python kodining natijasini aniqlang:", """a = 77
print(a >> 3)""", ["8", "616", "10", "11"], ">> 3 — 8 ga butun bo'lish: 77 // 8 = {out}.")
R(54, "Scratch'dagi «( ) mod ( )» (qoldiq) bloki nima qaytaradi?", "Birinchi sonni ikkinchisiga bo'lgandagi qoldiqni",
  ["Ikki sonning yig'indisini", "Bo'linmaning butun qismini", "Tasodifiy sonni"], "mod — bo'lishdan qoldiq, masalan 17 mod 5 = 2.")
R(55, "Photoshop'da bajarilgan amallar ro'yxatini ko'rsatib, tasvirni istalgan oldingi holatga qaytarish imkonini beruvchi panel qaysi?",
  "History (Tarix)", ["Layers (Qatlamlar)", "Swatches (Ranglar)", "Navigator"], "History paneli amallar tarixini saqlaydi.")
R(56, "Qaysi HTML tegi hujjatdan o'chirilgan matnni bildiradi va brauzer uni ustidan chizilgan holda ko'rsatadi?",
  "<del>", ["<ins>", "<mark>", "<sub>"], "<del> — o'chirilgan matn (ustidan chiziq); <ins> — qo'shilgan matn (tagiga chiziq).")
R(57, "Simsiz klaviatura kompyuterga odatda qaysi texnologiya orqali ulanadi?", "Bluetooth yoki radio USB-qabul qilgich",
  ["VGA", "HDMI", "SATA"], "VGA va HDMI — monitor, SATA — disk interfeysi.")
R(58, "AQSh Mudofaa vazirligi buyurtmasi bilan 1969-yilda ishga tushirilgan va Internetning asosiga aylangan tarmoq qaysi?",
  "ARPANET", ["Ethernet", "FidoNet", "Usenet"], "ARPANET — Internetning ilk asosi.")
R(59, "Ko'pchilik brauzerlarda kursorni manzil satriga tez o'tkazish uchun qaysi tugma ishlatiladi?", "F6",
  ["F5", "F11", "F12"], "F6 (yoki Ctrl+L) — manzil satri; F5 — yangilash, F11 — to'liq ekran, F12 — dasturchi vositalari.")
R(60, "Ommaviy ochiq onlayn kurslar (MOOC) uchun xos muammo qaysi?",
  "Kursni oxirigacha tugatuvchilar ulushi past — o'zini nazorat qilish qiyin",
  ["Faqat bitta tinglovchi uchun mo'ljallangan", "Internetsiz ishlaydi", "Faqat qog'oz darsliklar orqali o'tiladi"],
  "MOOC'da tinglovchilar ko'p, lekin mustaqil o'qish tufayli tugatish ulushi odatda past.")
R(61, "Quyidagilardan qaysi biri bulutli saqlash xizmati EMAS?", "Notepad", ["Google Drive", "Dropbox", "OneDrive"],
  "Notepad — kompyuterdagi oddiy matn muharriri.")
R(62, "Elektron jurnalga kirgan o'qituvchi faqat o'z sinflari baholarini tahrirlay oladi, boshqa sinflarnikini esa faqat ko'radi. Bu qaysi jarayonning natijasi?",
  "Avtorizatsiya", ["Autentifikatsiya", "Identifikatsiya", "Shifrlash"], "Avtorizatsiya — foydalanuvchiga ruxsat etilgan huquqlarni belgilash.")
R(63, "Foydalanuvchi parol va SMS-kodni kiritdi, tizim ularning to'g'riligini tekshirib, kirishga ruxsat berdi. Tekshirish bosqichi qanday ataladi?",
  "Autentifikatsiya", ["Avtorizatsiya", "Identifikatsiya", "Arxivlash"], "Autentifikatsiya — foydalanuvchi o'zi aytgan shaxs ekanini tasdiqlash.")
R(64, "Foydalanuvchi login (foydalanuvchi nomi)ni kiritib, tizimga o'zi kimligini bildirdi. Bu bosqich qanday ataladi?",
  "Identifikatsiya", ["Autentifikatsiya", "Avtorizatsiya", "Shifrlash"], "Identifikatsiya — o'zini tanitish; keyin autentifikatsiya va avtorizatsiya keladi.")
v = 300 * 1024 // 8
R(65, "Matn hajmi 300 Kbayt (har belgi 1 bayt). Uni «algoritm» so'zi takrorlanishidan iborat matn bilan almashtirsak, necha marta yozish kerak?",
  v, [37500, 30000, 2400], "300 · 1024 = 307 200 bayt; «algoritm» — 8 belgi; 307 200 / 8 = 38 400.")
