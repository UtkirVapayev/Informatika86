from rwlib import R, C, M, S, tobase
from itertools import product, permutations
import math

R(66, "Kompyuterning protsessor, operativ xotira, ona plata va quvvat bloki joylashgan asosiy korpusi qanday ataladi?",
  "Tizim bloki", ["Monitor", "Skaner", "Modem"], "Tizim bloki kompyuterning asosiy elektron qismlarini o'z ichiga oladi.")
R(67, "Informatika fanining asosiy o'rganish obyekti nima?", "Axborot va uni qayta ishlash jarayonlari",
  ["Faqat kompyuter qurilmalari", "Matematik formulalar", "Jamiyat tarixi"], "Informatika axborotni yig'ish, saqlash, uzatish va qayta ishlashni o'rganadi.")
R(68, "Excel: katakdagi mavjud ma'lumotni o'chirmasdan, uning ichida tahrirlashni boshlash uchun qaysi tugma bosiladi?",
  "F2", ["F4", "F7", "F12"], "F2 — katakni tahrirlash rejimi; F4 — havolani mutlaq qilish, F7 — imlo, F12 — «Saqlash» oynasi.")
R(69, "Windows 10/11: Win + Ctrl + F4 tugmalari nima qiladi?", "Joriy virtual ish stolini yopadi",
  ["Barcha oynalarni yig'adi", "Kompyuterni bloklaydi", "Yangi virtual ish stoli yaratadi"],
  "Win+Ctrl+D — yangi virtual stol, Win+Ctrl+F4 — joriy stolni yopish.")
R(70, "Tashkilot yoki loyihani ifodalovchi, osongina tanib olinadigan grafik belgi qanday ataladi?",
  "Logotip", ["Yorliq (shortcut)", "Ikonka fayli", "Fon rasmi"], "Logotip — brend yoki loyihaning grafik belgisi.")
R(71, "Windows 10/11: Win + I tugmalari nimani ochadi?", "Parametrlar (Settings) oynasini",
  ["Fayllar boshqaruvchisini", "Ish stolini", "Qidiruv oynasini"], "Win+I — Settings; Win+E — Fayllar boshqaruvchisi.")
R(72, "Windows 10/11: Win + X tugmalari nimani ochadi?", "Tizim vositalarining tezkor menyusini (Qurilmalar dispetcheri, Diskni boshqarish va h.k.)",
  ["Ekranni bloklaydi", "Qidiruvni ishga tushiradi", "Sana va vaqt oynasini"], "Win+X — «Quvvat foydalanuvchisi» menyusi.")
R(73, "Kompyuter yoqilganda dastlab ishga tushib, uskunalarni tekshiradigan va operatsion tizimni yuklashni boshlaydigan proshivka qaysi?",
  "BIOS/UEFI", ["Drayver", "Antivirus", "Brauzer"], "BIOS/UEFI apparatni tekshiradi (POST) va OT yuklovchisini ishga tushiradi.")
R(74, "Excel: B3:E7 diapazonida nechta katak bor?", 4 * 5, [15, 16, 24], "B–E — 4 ustun, 3–7 — 5 satr: 4 · 5 = 20.")
v = 0o325 + 0b1011 * 0x7 - 0x3C
R(75, "Hisoblang va javobni o'nlik sanoq sistemasida yozing: 325₈ + 1011₂ · 7₁₆ − 3C₁₆", v, [v + 7, v - 11, 290],
  "325₈ = 213, 1011₂ = 11, 3C₁₆ = 60; 213 + 77 − 60 = 230.")
R(76, "Excel: C2:F9 diapazonida nechta katak bor?", 4 * 8, [28, 36, 24], "C–F — 4 ustun, 2–9 — 8 satr: 32.")
R(77, "Excel: katak ustida sichqonchaning chap tugmasi ikki marta tez bosilsa nima bo'ladi?",
  "Katak tahrirlash rejimiga o'tadi", ["Katak o'chadi", "Yangi varaq qo'shiladi", "Ustun yashiriladi"],
  "Bir marta bosish katakni tanlaydi, ikki marta bosish esa tahrirlash rejimini yoqadi (F2 kabi).")
a, b = 0x24, 0x0F  # 36 va 15 -> 39
hyp = int(math.isqrt(a * a + b * b))
R(78, "To'g'ri burchakli uchburchakning katetlari 24₁₆ va F₁₆ ga teng. Gipotenuzani o'n oltilik sanoq sistemasida toping.",
  tobase(hyp, 16), ["39", "33", "2D"], "24₁₆ = 36, F₁₆ = 15; √(36² + 15²) = 39 = 27₁₆.")
R(79, "PowerPoint: tahrirlash rejimida yangi slayd qo'shish uchun qaysi tugmalar ishlatiladi?", "Ctrl+M",
  ["Ctrl+N", "Ctrl+D", "Ctrl+S"], "Ctrl+M — yangi slayd; Ctrl+N — yangi taqdimot; Ctrl+D — slaydni nusxalash.")
R(80, "PowerPoint: namoyish vaqtida klaviaturadagi B tugmasi bosilsa nima bo'ladi?", "Ekran vaqtincha qora rangga o'tadi",
  ["Birinchi slaydga o'tiladi", "Namoyish tugaydi", "Oldingi slaydga qaytiladi"], "B (black) — qora ekran, W (white) — oq ekran; yana bosilsa namoyish davom etadi.")
R(81, "Word: End tugmasi kursorni qayerga o'tkazadi?", "Joriy satr oxiriga", ["Hujjat oxiriga", "Sahifa oxiriga", "Abzas boshiga"],
  "End — satr oxiri; Ctrl+End — hujjat oxiri.")
R(82, "Word odatda yangi hujjatni qaysi ko'rinish rejimida ochadi?", "Sahifa belgilash (Print Layout)",
  ["O'qish rejimi", "Struktura (Outline)", "Veb-hujjat"], "Standart rejim — Print Layout (Razmetka stranitsy).")
R(83, "Word: belgining Unicode kodini yozib, so'ng Alt+X bosilsa nima bo'ladi?", "Kod mos belgiga aylanadi",
  ["Hujjat yopiladi", "Matn katta harfga o'tadi", "Imlo tekshiruvi boshlanadi"], "Masalan 00A9 yozib Alt+X bosilsa © belgisi chiqadi.")
R(84, "Word: avtomatik almashtirish yoqilgan bo'lsa, qaysi belgilar ketma-ketligi avtomatik ravishda ® belgisiga aylanadi?",
  "(r)", ["(c)", "(tm)", "(e)"], "(c) → ©, (r) → ®, (tm) → ™.")
R(85, "Word: matn ichiga ¿, §, Ω kabi klaviaturada yo'q belgilarni qo'yish uchun qaysi buyruqdan foydalaniladi?",
  "Insert (Vstavka) → Symbol (Simvol)", ["Home → Font", "Layout → Columns", "Review → Spelling"], "Maxsus belgilar «Simvol» oynasidan qo'yiladi.")
R(86, "Word: yangi abzas boshlamasdan, faqat yangi satrga o'tish (satr uzilishi) uchun qaysi tugmalar bosiladi?",
  "Shift+Enter", ["Ctrl+Enter", "Alt+Enter", "Tab"], "Shift+Enter — satr uzilishi; Ctrl+Enter — sahifa uzilishi.")
R(87, "Word: hujjat qog'ozga qanday chop etilsa, ekranda ham xuddi shunday (hoshiyalar, sarlavhalar, rasmlar bilan) ko'rinadigan rejim qaysi?",
  "Sahifa belgilash (Print Layout)", ["Qoralama (Draft)", "Struktura (Outline)", "Veb-hujjat"], "Print Layout — chop etiladigan ko'rinish.")
R(88, "Word: hujjat ekran o'lchamiga moslashib, asboblar paneli yashiriladigan va matnni qulay o'qishga mo'ljallangan rejim qaysi?",
  "O'qish rejimi (Read Mode)", ["Sahifa belgilash", "Qoralama", "Struktura"], "Read Mode o'qish uchun mo'ljallangan.")
R(89, "Word: kolontitul, rasm va sahifa chegaralari ko'rsatilmaydigan, faqat matnni tez yozish va tahrirlash uchun soddalashtirilgan rejim qaysi?",
  "Qoralama (Draft)", ["O'qish rejimi", "Sahifa belgilash", "Veb-hujjat"], "Draft rejimi matn bilan ishlashga mo'ljallangan.")
R(90, "Word: raqamlangan ro'yxatda bo'sh element turibdi. Ro'yxatni tugatib, oddiy abzasga o'tish uchun nima qilinadi?",
  "Enter ni yana bir marta bosish (yoki Backspace)", ["Tab ni bosish", "Ctrl+Z ni ikki marta bosish", "F4 ni bosish"],
  "Bo'sh ro'yxat elementida Enter yoki Backspace raqamlashni olib tashlaydi.")
R(91, "Word: Ctrl+Shift+> tugmalari nima qiladi?", "Belgilangan matn shriftini kattalashtiradi",
  ["Hujjat masshtabini kattalashtiradi", "Yangi sahifa qo'shadi", "Matnni o'ngga tekislaydi"], "Ctrl+Shift+> / < — shrift o'lchamini oshirish/kamaytirish.")
R(92, "Word: ochiq hujjatni boshqa nom bilan saqlash oynasini qaysi tugma ochadi?", "F12", ["Ctrl+N", "F7", "Ctrl+P"],
  "F12 — «Boshqa nom bilan saqlash»; Ctrl+N — yangi hujjat, F7 — imlo, Ctrl+P — chop etish.")
R(93, "Word: «10 kg» kabi ikki qism satr oxirida bir-biridan ajralib qolmasligi uchun ular orasiga nima qo'yiladi?",
  "Uzilmas probel (Ctrl+Shift+Probel)", ["Ikkita oddiy probel", "Tab belgisi", "Satr uzilishi"], "Uzilmas probel so'zlarni bitta satrda ushlab turadi.")
R(94, "Word: Ctrl+U tugmalari nima qiladi?", "Belgilangan matnning tagiga chiziq tortadi",
  ["Matnni qalin qiladi", "Matnni kursiv qiladi", "Matnning ustidan chiziq tortadi"], "Ctrl+B — qalin, Ctrl+I — kursiv, Ctrl+U — tagiga chizish.")
R(95, "Word: har bir sahifada takrorlanadigan sahifa raqami, sarlavha yoki sana odatda qayerga joylashtiriladi?",
  "Kolontitullarga (sahifaning yuqori va pastki chetlari)", ["Faqat birinchi sahifaga", "Matn ichidagi jadvalga", "Izohlar paneliga"],
  "Yuqori va pastki kolontitullar har sahifada takrorlanadi.")
R(96, "Tarmoqdagi qurilmani yagona tarzda aniqlaydigan mantiqiy manzil qanday ataladi?", "IP-manzil",
  ["Shlyuz", "Tarmoq niqobi", "Port raqami"], "IP-manzil tarmoqdagi qurilma manzili; niqob tarmoq qismini ajratadi.")
n = len(list(permutations('12345', 3)))
R(97, "1, 2, 3, 4, 5 raqamlaridan raqamlari takrorlanmaydigan nechta uch xonali son tuzish mumkin?", n, [125, 10, 20],
  "5 · 4 · 3 = 60.")
n = len([p for p in product('123', repeat=2)])
R(98, "1, 2, 3 raqamlaridan (raqamlar takrorlanishi MUMKIN) nechta ikki xonali son tuzish mumkin?", n, [6, 3, 27],
  "Har xona 3 xil: 3 · 3 = 9.")
R(99, "Elektron raqamli imzo yaratishda qaysi turdagi shifrlash qo'llanadi?",
  "Asimmetrik (yopiq va ochiq kalit juftligi)", ["Faqat simmetrik", "Shifrlashsiz arxivlash", "Faqat Sezar shifri"],
  "Imzo yopiq kalit bilan yaratiladi, ochiq kalit bilan tekshiriladi.")
R(100, "Quyidagilardan qaysi biri raqamli imzo algoritmi?", "RSA", ["AES", "DES", "MD5"],
  "AES va DES — simmetrik shifrlar, MD5 — xesh funksiya; RSA imzo va shifrlash uchun ishlatiladi.")
best = max(x for x in range(-50, 50) if not x >= 20 and x % 2 == 1)
R(101, "NOT (X >= 20) AND (X toq son) ifoda ROST bo'ladigan eng katta butun X ni toping.", best, [21, 18, 17],
  "X < 20 va toq — eng kattasi 19.")
best = min(x for x in range(0, 100) if not x <= 24 and x % 3 == 0)
R(102, "NOT (X <= 24) AND (X 3 ga bo'linadi) ifoda ROST bo'ladigan eng kichik butun X ni toping.", best, [25, 24, 30],
  "X > 24 va 3 ga karrali — eng kichigi 27.")
R(103, "Obyektning xossalari va ular orasidagi bog'lanishlarni formulalar, tenglamalar va mantiqiy munosabatlar orqali ifodalash qanday model?",
  "Matematik model", ["Natural (moddiy) model", "Grafik model", "Og'zaki model"], "Formulalar va tenglamalar — matematik model.")
R(104, "Mulohazalarni baholang.\nAli: «Windows'da Win+L kompyuterni bloklaydi.»\nVali: «Windows'da Win+E Parametrlar oynasini ochadi.»",
  "Faqat Alining fikri rost", ["Ikkalasining fikri rost", "Ikkalasining fikri yolg'on", "Faqat Valining fikri rost"],
  "Win+L — bloklash (rost); Win+E — Fayllar boshqaruvchisi, Parametrlar esa Win+I (yolg'on).")
R(105, "Python'da ^ operatori butun sonlar ustida qanday amal bajaradi?", "Bitli «istisno qiluvchi YOKI» (XOR)",
  ["Darajaga ko'tarish", "Bitli inkor", "Mantiqiy VA"], "Darajaga ko'tarish ** bilan yoziladi; 6 ^ 3 = 5.")
nums = [7404, 6915, 4052, 9998]
ok = [x for x in nums if x % 2 == 0 and x % 3 == 0]
assert len(ok) == 1
R(106, "«N juft son» AND «N soni 3 ga bo'linadi» ifoda ROST bo'ladigan N ni toping.", ok[0], [x for x in nums if x != ok[0]],
  "Raqamlar yig'indisi 3 ga bo'linishi va oxirgi raqam juft bo'lishi kerak: 7404 (7+4+0+4 = 15).")
# 8 lik sistemada 5 dan boshlab sonlar ketma-ket yoziladi; 20 ta raqam yozildi
seq, cnt, k = [], 0, 5
while cnt < 21:
    s = tobase(k, 8); seq.append(s); cnt += len(s); k += 1
assert cnt == 21
R(107, "Sakkizlik sanoq sistemasidagi sonlar 5 dan boshlab ketma-ket, bo'sh joysiz yozildi. Jami 21 ta raqam yozilgan bo'lsa, oxirgi yozilgan son qaysi (sakkizlikda)?",
  seq[-1], ["17", "21", "22"],
  "5, 6, 7 — 3 raqam; qolgan 18 raqam — 9 ta ikki xonali son: 10₈, 11₈, …, 17₈, 20₈.")
v = int('1101', 2) * (int('110', 2) + int('11', 2))
R(108, "Ikkilik ifoda: 1101 · (110 + 11). Natijani o'nlik sistemada yozganda u qanday son bo'ladi?", v, [v + 13, 108, 99],
  "1101₂ = 13, 110₂ + 11₂ = 6 + 3 = 9; 13 · 9 = 117.")
R(109, "Ali: «Ketma-ket keladigan istalgan 3 ta natural sonning yig'indisi 11₂ ga bo'linadi.»\nVali: «Ketma-ket keladigan istalgan 4 ta natural sonning yig'indisi 4 ga bo'linadi.»\nMulohazalarni baholang.",
  "Ali — ROST, Vali — YOLG'ON", ["Ali — ROST, Vali — ROST", "Ali — YOLG'ON, Vali — ROST", "Ali — YOLG'ON, Vali — YOLG'ON"],
  "n + (n+1) + (n+2) = 3n + 3 — doim 3 (=11₂) ga bo'linadi. 1+2+3+4 = 10 esa 4 ga bo'linmaydi.")
R(110, "11111010000₂ sonini o'nlik sanoq sistemasiga o'tkazing.", int('11111010000', 2), [2001, 1999, 2010],
  "11111010000₂ = 1024 + 512 + 256 + 128 + 64 + 16 = 2000.")
v = int('10110100', 2) + int('217', 8) - 0x9C
R(111, "Hisoblang va natijani o'nlik sistemada yozing: 10110100₂ + 217₈ − 9C₁₆", v, [v + 16, v - 8, 323],
  "10110100₂ = 180, 217₈ = 143, 9C₁₆ = 156; 180 + 143 − 156 = 167.")
R(112, "Beshlik sanoq sistemasida yozilgan 243 sonining to'rtlik sanoq sistemasidagi oxirgi raqami qanday?",
  tobase(int('243', 5), 4)[-1], [d for d in "0123" if d != tobase(int('243', 5), 4)[-1]],
  "243₅ = 73; 73 mod 4 = 1 — oxirgi raqam qoldiqqa teng.")
seq, cnt, k = [], 0, 9
while cnt < 15:
    s = tobase(k, 16); seq.append(s); cnt += len(s); k += 1
R(113, "O'n oltilik sanoq sistemasidagi sonlar 9 dan boshlab ketma-ket, bo'sh joysiz yozildi. Jami " + str(cnt) + " ta raqam yozilgan bo'lsa, oxirgi yozilgan son qaysi (o'n oltilikda)?",
  seq[-1], [x for x in ["F", "1A", "13", "12"] if x != seq[-1]][:3],
  "9, A, B, C, D, E, F — 7 ta bir xonali; so'ng 10, 11, 12 … har biri 2 raqam. Oxirgi son " + seq[-1] + "₁₆.")
R(114, "2¹⁵ sonining sakkizlik sanoq sistemasidagi oxirgi raqami qanday?", tobase(2 ** 15, 8)[-1], ["2", "4", "1"],
  "2¹⁵ = 8⁵ = 100000₈ — oxirgi raqam 0.")
target = 100
cands = ["100101", "11011", "100100", "101010"]
good = [c for c in cands if set(tobase(target - int(c, 2), 2)) == {'1'}]
assert len(good) == 1, good
R(115, "Shunday N₂ sonini toping: 100₁₀ − N ayirmasining ikkilik yozuvi faqat 1 raqamlaridan iborat bo'lsin.",
  good[0], [c for c in cands if c != good[0]], f"N = {good[0]}₂ = {int(good[0], 2)}; 100 − {int(good[0], 2)} = {100 - int(good[0], 2)} = {tobase(100 - int(good[0], 2), 2)}₂.")
R(116, "2730₁₀ sonini o'n oltilik sanoq sistemasiga o'tkazing.", tobase(2730, 16), ["AAB", "BBA", "A2A"], "2730 = 10·256 + 10·16 + 10 = AAA₁₆.")
R(117, "7E9₁₆ sonini o'nlik sanoq sistemasiga o'tkazing.", 0x7E9, [2024, 2026, 1993], "7·256 + 14·16 + 9 = 2025.")
R(118, "3723₈ sonini o'nlik sanoq sistemasiga o'tkazing.", 0o3723, [2013, 2012, 1995], "3·512 + 7·64 + 2·8 + 3 = 1536 + 448 + 16 + 3 = 2003.")
R(119, "11111100110₂ sonini o'n oltilik sanoq sistemasiga o'tkazing.", tobase(0b11111100110, 16), ["7F6", "FE6", "7E5"],
  "Ikkilik raqamlarni o'ngdan to'rttadan guruhlaymiz: 111 1110 0110 → 7E6.")
# 120 — kvadrat bo'lishi uchun sonlarni tanlaymiz
a, b = int('24', 8), int('2D', 16)  # 20 va 45 -> 900 -> tomon 30
assert math.isqrt(a * b) ** 2 == a * b
side = math.isqrt(a * b)
R(120, "Birinchi maydonning bo'yi 2D₁₆ m, eni 24₈ m. Ikkinchi maydon kvadrat shaklida va yuzasi birinchisiga teng. Ikkinchi maydon perimetrini o'n oltilik sistemada toping.",
  tobase(4 * side, 16), ["1E", "5A", "84"], f"2D₁₆ = 45, 24₈ = 20; yuza 900, tomon 30, perimetr 120 = 78₁₆.")
R(121, "Kvadrat maydonning tomoni 14₈ m. Uning bir qismi — bo'yi 6 m, eni 10₈ m bo'lgan to'g'ri to'rtburchak — ekilmagan. Ekilgan qism yuzasini o'n oltilik sistemada toping.",
  tobase(12 * 12 - 6 * 8, 16), ["90", "30", "48"], "14₈ = 12; 12² = 144; 10₈ = 8; 6 · 8 = 48; 144 − 48 = 96 = 60₁₆.")
vals = [int('120', 3), int('201', 3), int('112', 3)]
avg = sum(vals) // 3
assert sum(vals) % 3 == 0
R(122, "Uchta o'quvchining ballari uchlik sanoq sistemasida 120, 201 va 112 deb yozilgan. O'rtacha ballni beshlik sanoq sistemasida toping.",
  tobase(avg, 5), ["32", "23", "16"], f"120₃ = 15, 201₃ = 19, 112₃ = 14; o'rtacha (15 + 19 + 14) / 3 = 16 = 31₅.")
R(123, "Qidiruv tizimida «A & B» so'rovi ikkala so'z ham bor sahifalarni topadi. A bo'yicha 60 ming, B bo'yicha 45 ming, «A | B» bo'yicha 80 ming sahifa topildi. «A & B» bo'yicha nechta (ming) sahifa topiladi?",
  60 + 45 - 80, [105, 15, 35], "|A ∪ B| = |A| + |B| − |A ∩ B| → 80 = 60 + 45 − x → x = 25.")
R(124, "Elektron pochta xatlarini serverga yuborish uchun ishlatiladigan protokol qaysi?", "SMTP", ["IMAP", "POP3", "FTP"],
  "SMTP — xat yuborish; IMAP va POP3 — xatni qabul qilish; FTP — fayl uzatish.")
C(125, "Python kodining natijasini aniqlang:", """x = 482
a = x % 10
b = x // 100
c = x // 10 % 10
print(a < b < c)""", ["False", "True", "Xato chiqadi", "2 4 8"], "a = 2, b = 4, c = 8; 2 < 4 < 8 — {out}.")
