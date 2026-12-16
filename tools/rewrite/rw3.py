from rwlib import R, C, M, S, tobase, run
import ipaddress

INTRO = "Python kodining natijasini aniqlang:"
C(126, INTRO, """x, y = 2, 0
print(x and y, x or y, not y)""", ["2 0 True", "0 2 False", "True True False", "0 2 1"],
  "and birinchi «yolg'on» qiymatni (0), or birinchi «rost» qiymatni (2) qaytaradi; not 0 = True: {out}.")
C(127, INTRO, """def f(n):
    if n <= 2:
        return 1
    return 2 * f(n - 1) - f(n - 2) + 1
print(f(6))""", ["16", "21", "11", "6"], "f(1)=1, f(2)=1, f(3)=2, f(4)=4, f(5)=7, f(6)={out}.")
C(128, INTRO, """d = lambda p: p + 3
t = lambda a: a * 2
x = 4
x = t(d(x))
x = d(t(x))
print(x)""", ["31", "17", "28", "22"], "d(4) = 7, t(7) = 14; t(14) = 28, d(28) = {out}.")
R(129, "Python'da return kalit so'zi qanday vazifani bajaradi?", "Funksiyadan qiymat qaytaradi va funksiyani tugatadi",
  ["Yangi funksiyani e'lon qiladi", "Siklni keyingi qadamga o'tkazadi", "Modulni yuklaydi"], "def — e'lon qilish, return — qiymat qaytarish, continue — sikl, import — modul.")
C(130, "Python kodining natijasini aniqlang:", "print(-20 | 6)", ["26", "-26", "-14", "4"], "−20 = ...101100₂, 6 = 000110₂; YOKI natijasi ...101110₂ = {out}.")
C(131, "Python kodining natijasini aniqlang:", "print(-20 & 6)", ["0", "6", "-20", "2"], "−20 = ...101100₂, 6 = 000110₂; VA natijasi 000100₂ = {out}.")
C(132, INTRO, """def F(n):
    if n <= 2:
        return n
    return F(n - 1) + F(n - 2)
print(F(7))""", ["13", "34", "8", "11"], "F(1)=1, F(2)=2, F(3)=3, F(4)=5, F(5)=8, F(6)=13, F(7)={out}.")
C(133, INTRO, """s = "Bugun dars juda qiziq"
print(s.find('dars'))""", ["5", "7", "-1", "4"], "Indekslar 0 dan: «Bugun » 6 ta belgi, demak 'dars' {out}-pozitsiyadan boshlanadi.")
C(134, INTRO, """s = "ota ona ota bobo"
print(s.find('ota', 2))""", ["0", "2", "-1", "4"], "Qidiruv 2-indeksdan boshlanadi; birinchi 'ota' (0) o'tkazib yuboriladi, keyingisi {out}-indeksda.")
R(135, "Qaysi kod True chiqaradi?", "print(2.0 == 2)", ["print('5' == 5)", "print([] is [])", "print(3 in [[3], 4])"],
  "2.0 == 2 → True; '5' satr va 5 son teng emas; ikki alohida bo'sh ro'yxat turli obyekt; 3 ichki ro'yxatda, tashqisida emas.")
C(136, INTRO, """s = 0
for i in range(10, 0, -4):
    for j in range(1, 4):
        s += i // j
print(s)""", ["26", "30", "22", "33"], "i = 10, 6, 2; j = 1, 2, 3: (10+5+3) + (6+3+2) + (2+1+0) = {out}.")
C(137, INTRO, """x = [7, ['a', ['uch', 'besh']], 9]
print(x[1][1][0][2])""", ["u", "b", "c", "h"], "x[1] = ['a', [...]]; x[1][1] = ['uch', 'besh']; x[1][1][0] = 'uch'; 2-indeks — '{out}'.")
C(138, INTRO, """def F(n):
    if n == 1:
        return 3
    return F(n - 1) * 2 - 1
print(F(5))""", ["17", "33", "48", "9"], "F(1)=3, F(2)=5, F(3)=9, F(4)=17, F(5)={out}.")
C(139, INTRO, """s = [['olma', 'nok'], [5, 8]]
print(s[0][0][2])""", ["l", "o", "k", "5"], "s[0][0] = 'olma', 2-indeksdagi belgi '{out}'.")
C(140, INTRO, """def r(q):
    return q + 5
def s(q):
    return q * 2
x = 3
x = s(r(x))
x = r(s(x))
print(x)""", ["21", "26", "16", "37"], "r(3) = 8, s(8) = 16; s(16) = 32, r(32) = {out}.")
R(141, "print(? & 6) natijasi 2 bo'lishi uchun ? o'rniga qaysi sonni qo'yish kerak?", 3, [4, 5, 1],
  "3 = 011₂, 6 = 110₂; 011 & 110 = 010₂ = 2. 4 & 6 = 4, 5 & 6 = 4, 1 & 6 = 0.")
R(142, "Python'da and, or, not qanday operatorlar?", "Mantiqiy", ["Bitli", "Arifmetik", "Taqqoslash"],
  "and, or, not — mantiqiy; &, |, ^, ~ — bitli operatorlar.")
C(143, INTRO, """s1 = "dasturlash"
s2 = "Python tili"
print(s1[:6] + s2[-4:])""", ["dasturtili", "dastur tili", "lashtili", "dasturPython"], "s1[:6] = 'dastur', s2[-4:] = 'tili' → '{out}'.")
R(144, """Kiritilgan qiymat 12 bo'lsa, dastur natijasi qanday?
s = int(input())
c = s * 2 - abs(-30)
print(c)""", -6, [54, 6, "Xatolik"], "12 · 2 − 30 = −6.")
C(145, INTRO, """f = lambda x: bool(x % 3)
print(f(9), f(10))""", ["True True", "False False", "True False"], "9 % 3 = 0 → False; 10 % 3 = 1 → True: {out}.")
C(146, INTRO, """a = [[0]] * 3
a[0].append(1)
print(a)""", ["[[0, 1], [0], [0]]", "[[0], [0], [0]]", "[[0, 1]]"], "[[0]] * 3 — bitta ichki ro'yxatga uchta havola; o'zgarish hammasida ko'rinadi: {out}.")
C(147, INTRO, """b = [ch * 2 for ch in 'kod']
print(b)""", ["['kodkod']", "['k', 'o', 'd']", "['kk', 'oo']"], "Har bir harf 2 marta takrorlanadi: {out}.")
C(148, INTRO, """def f(n):
    if n < 2:
        return n
    return f(n // 2) + n % 2
print(f(13))""", ["13", "6", "2", "1"], "f(n) — n ning ikkilik yozuvidagi birlar soni: 13 = 1101₂ → {out}.")
C(149, INTRO, """for i in range(1, 7):
    if i % 3 == 0:
        continue
    print(i, end=' ')""", ["1 2 3 4 5 6", "3 6", "1 2 4 5 6"], "3 ga bo'linadiganlar continue bilan o'tkazib yuboriladi: {out}.")
C(150, INTRO, """a = [[0] * 3 for _ in range(2)]
a[0][1] = 7
print(a[1][1])""", ["7", "3", "None"], "List comprehension har satr uchun alohida ro'yxat yaratadi, shuning uchun a[1] o'zgarmaydi: {out}.")
R(151, "256 rangli rastr tasvir 16 rangli formatga o'tkazilganda hajmi 30 Kbaytga kamaydi. Dastlabki hajm necha Kbayt edi?", 60, [30, 120, 45],
  "256 rang — 8 bit, 16 rang — 4 bit: hajm ikki marta kamayadi. Kamayish = yarim hajm = 30 Kbayt, demak dastlab 60 Kbayt.")
R(152, "Qaysi qatorda faqat grafik fayl formatlari berilgan?", "png, jpg, svg, gif", ["png, docx, gif, mp3", "bmp, txt, jpg, xlsx", "svg, pdf, wav, png"],
  "docx, txt, xlsx — hujjatlar; mp3, wav — audio; pdf — hujjat formati.")
R(153, "Tasvirni piksellar to'ri ko'rinishida saqlaydigan grafika turi qaysi?", "Rastrli grafika", ["Vektorli grafika", "Fraktal grafika", "3D grafika"],
  "Rastr — piksellar; vektor — geometrik figuralar formulalari; fraktal — takrorlanuvchi formulalar.")
R(154, "Printer yoki skaner ruxsatini ifodalovchi «dpi» qanday ma'noni anglatadi?", "Bir dyuymdagi nuqtalar soni", ["Bir santimetrdagi piksellar soni", "Bir soniyadagi kadrlar soni", "Rang chuqurligi"],
  "dpi — dots per inch, bir dyuymdagi nuqtalar soni.")
R(155, "Adobe Photoshop o'z hujjatlarini qatlamlari bilan birga qaysi formatda saqlaydi?", "PSD", ["CDR", "AI", "PNG"],
  "PSD — Photoshop; CDR — CorelDRAW; AI — Illustrator; PNG qatlamlarni saqlamaydi.")
R(156, "Photoshop'da butun tasvir yoki qatlamni belgilash (Select All) uchun qaysi tugmalar ishlatiladi?", "Ctrl+A", ["Ctrl+T", "Ctrl+D", "Ctrl+J"],
  "Ctrl+A — hammasini belgilash; Ctrl+D — belgilashni bekor qilish; Ctrl+T — erkin o'zgartirish; Ctrl+J — qatlamni nusxalash.")
R(157, "CSS'da #FFFFFF rang kodi qaysi rangni bildiradi?", "Oq", ["Qora", "Qizil", "Kulrang"], "Uchala kanal ham maksimal (FF) — oq rang; #000000 — qora.")
v = 64000 * 60 // 16
R(158, "Modem tezligi 64 000 bit/s. 16 bitli Unicode'da kodlangan matnning nechta belgisini 1 daqiqada uzatish mumkin?", v,
  [v * 2, 64000, 4000], "64 000 · 60 = 3 840 000 bit; 3 840 000 / 16 = 240 000 belgi.")
R(159, "Ishtirokchilar real vaqtda matnli xabarlar orqali yozishadigan Internet xizmati qanday ataladi?", "Chat", ["Elektron pochta", "Forum", "Blog"],
  "Chat — real vaqtdagi muloqot; pochta va forumda javob kechikib kelishi mumkin.")
R(160, "Turli joylardagi ishtirokchilar ovoz va video orqali bir vaqtda muloqot qiladigan yig'ilish qanday ataladi?", "Videokonferensiya",
  ["Elektron pochta ro'yxati", "Veb-forum", "Podkast"], "Videokonferensiya (telekonferensiyaning bir turi) — real vaqtdagi audio-video muloqot.")
R(161, "Google kompaniyasini 1998-yilda kimlar asos solgan?", "Larri Peyj va Sergey Brin", ["Bill Geyts va Pol Allen", "Stiv Jobs va Stiv Voznyak", "Mark Sukerberg va Eduardo Saverin"],
  "Google — Peyj va Brin; Microsoft — Geyts va Allen; Apple — Jobs va Voznyak; Facebook — Sukerberg.")
net = ipaddress.ip_network('172.16.40.0/21')
R(162, "Xost IP-manzili 172.16.45.10, tarmoq manzili 172.16.40.0. Niqobning uchinchi bayti uchun eng katta mumkin qiymat qancha?", 248, [240, 252, 255],
  "45 = 00101101₂, 40 = 00101000₂: birinchi 5 bit mos, oltinchisi farq qiladi. Niqob 11111000₂ = 248 dan katta bo'lsa, tarmoq manzili 40 bo'lmay qoladi.")
R(163, "Tarmoq niqobi 255.255.252.0 bo'lsa, shu tarmoqda nechta xostga manzil berish mumkin?", 2 ** 10 - 2, [1024, 252, 510],
  "Xost qismi 10 bit: 2¹⁰ − 2 = 1022 (tarmoq va broadcast manzillari ayiriladi).")
R(164, "Davlat va tashkilotlarni kiberhujumlardan himoya qilish sohasi qanday ataladi?", "Kiberxavfsizlik", ["Kibersport", "Kriptovalyuta", "Elektron tijorat"],
  "Kiberxavfsizlik — axborot tizimlarini hujumlardan himoyalash.")
R(165, "Raqamli signalni aloqa liniyasi orqali uzatish uchun analog signalga va aksincha o'zgartiruvchi qurilma qanday ataladi?", "Modem",
  ["Router", "Kommutator (switch)", "Skaner"], "MOdulyator-DEModulyator — modem.")
R(166, "Uylarga Internetni optik tola kabeli orqali yetkazish texnologiyasi qanday ataladi?", "FTTH (GPON)", ["ADSL", "Dial-up", "Bluetooth"],
  "FTTH — Fiber To The Home; ADSL va Dial-up telefon liniyasidan foydalanadi.")
R(167, "Qaysi qatorda faqat arxivlovchi dasturlar berilgan?", "7-Zip, WinRAR, WinZip", ["WinRAR, WinWord, 7-Zip", "Paint, WinZip, Excel", "Chrome, 7-Zip, Notepad"],
  "WinWord, Paint, Excel, Chrome, Notepad arxivlovchi emas.")
R(168, "Qaysi parol eng ishonchli hisoblanadi?", "Kv7#pL2!rQ9z", ["12345678", "ism2001", "parol"], "Uzun, katta-kichik harf, raqam va belgilar aralashgan parolni topish qiyin.")
R(169, "Doimiy shtatda emas, alohida buyurtmalar asosida kelishilgan haq evaziga masofadan ishlovchi mutaxassis qanday ataladi?", "Frilanser",
  ["Shtatdagi xodim", "Stajyor", "Auditor"], "Frilanser — buyurtma asosida mustaqil ishlovchi.")
R(170, "Dastur va ma'lumotlar foydalanuvchi kompyuterida emas, Internet orqali masofaviy serverlarda saqlanib ishlaydigan model qanday ataladi?",
  "Bulutli texnologiya", ["Lokal tarmoq", "Offlayn ilova", "Faqat BIOS"], "Bulutli hisoblash — resurslar Internet orqali xizmat sifatida beriladi.")
R(171, "Autentifikatsiyaning ikki bosqichli (2FA) usuli nimani anglatadi?", "Paroldan tashqari ikkinchi tasdiq (SMS-kod, ilova kodi) ham talab qilinadi",
  ["Parolni ikki marta kiritish", "Ikki xil brauzerdan kirish", "Ikki foydalanuvchining bitta parol ishlatishi"], "2FA — ikki turli omil: bilgan narsa (parol) va ega bo'lgan narsa (telefon).")
net = ipaddress.ip_network('10.0.5.130/27', strict=False)
R(172, "Xost manzili 10.0.5.130/27. Bu xost tegishli bo'lgan tarmoq manzili qaysi?", str(net.network_address), ["10.0.5.96", "10.0.5.160", "10.0.5.0"],
  "/27 — niqob 255.255.255.224, bloklar 32 talik: 128–159. Tarmoq manzili 10.0.5.128.")
R(173, """JavaScript kodining natijasini aniqlang:
const a = "Sinfda 24 qiz va 17 o'g'il bor";
let s = "";
for (const ch of a) {
  if (ch >= "0" && ch <= "9") {
    if (Number(ch) % 2 === 0) s = s + ch;
    else s = ch + s;
  }
}
console.log(s);""", "7124", ["2417", "1724", "4271"], "Raqamlar tartibi: 2 (oxiriga) → «2»; 4 → «24»; 1 (boshiga) → «124»; 7 (boshiga) → «7124».")
target = 0x5A + int('17', 8)  # 90 + 15 = 105
cands = ['1101001', '1100100', '1101110', '1011111']
less = sum(1 for c in cands if int(c, 2) < target)
R(174, "Quyidagi ikkilik sonlardan nechtasi 5A₁₆ + 17₈ dan kichik?\n1) 1101001  2) 1100100  3) 1101110  4) 1011111", f"{less} ta",
  [f"{x} ta" for x in [1, 3, 4] if x != less][:3] if less != 2 else ["1 ta", "3 ta", "4 ta"],
  "5A₁₆ + 17₈ = 90 + 15 = 105. Sonlar: 105, 100, 110, 95 — 105 dan kichiklari 100 va 95, ya'ni 2 ta.")
A, B = int('103', 5), int('109', 12)
R(175, "[A; B] oralig'ida nechta natural son bor (chegaralar ham kiradi)?\nA — 3 raqami qatnashgan eng kichik uch xonali beshlik son;\nB — 9 raqami qatnashgan eng kichik uch xonali o'n ikkilik son.",
  B - A + 1, [B - A, B - A + 2, B - A - 1], f"A = 103₅ = {A}, B = 109₁₂ = {B}; {B} − {A} + 1 = {B - A + 1}.")
A, B = int('555', 6), int('1000', 8)
R(176, "Oltilik sanoq sistemasidagi eng katta uch xonali son va sakkizlik sistemadagi eng kichik to'rt xonali son orasida (ikkala chegara ham kiradi) nechta natural son bor?",
  B - A + 1, [B - A, B - A + 2, B + A], f"555₆ = {A}, 1000₈ = {B}; {B} − {A} + 1 = {B - A + 1}.")
