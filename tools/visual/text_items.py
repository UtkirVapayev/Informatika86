"""3-bosqich: qo'lda yozilgan matnli savollar (Claude, ekspert tekshiruvi uchun). Asosan vaziyatli, «qo'llash» darajasidagi savollar."""
import random

S1, S3, S5, S6, S7, S10 = '1. Axborot va raqamli savodxonlik', '3. Mantiq va algoritmlar', '5. Grafika va veb', '6. Tarmoqlar', '7. Xavfsizlik va raqamli xizmatlar', '10. Pedagogik mahorat'
T_AX, T_ALG, T_GR, T_NET, T_SEC = "Axborot, kodlash, o'lchov birliklari", 'Algoritmlar', 'Grafika', 'Tarmoqlar va Internet', 'Xavfsizlik va raqamli xizmatlar'
M_ALG = "Algoritm tushunchasi, xossalari va turlari: 9-sinf (2015), 4–10-darslar, 13–28-betlar; 9-sinf (2020), 13–14-darslar, 28-bet"
M_BLUM = "Mavlonova, Umumiy pedagogika, VI bob; Pedagogik mahorat jurnali 2025-8: Blum taksonomiyasi va baholash"
M_SMM = "SMM, CMS, LMS, MOOC, Web-freelance: 8-sinf (2020), M.Fayziyeva, Sayfurov"
M_GR = "Rastr va vektor grafika, grafik formatlar: 7-sinf (2021), 50–73-betlar"
M_AX = "Axborot tushunchasi, xossalari va axborot jarayonlari: 5-sinf (2020), 2–3-darslar, 10–18-betlar"
M_MU = "Mualliflik huquqi va litsenziyalar: 6-sinf (2021), 87–107-betlar"
M_DARS = "Mavlonova, Umumiy pedagogika, V bob: dars turlari va o'qitish shakllari, 135-bet"
M_FISH = "Fishing, vishing va ijtimoiy muhandislik: 10–11-sinf, Cambridge (2023)"
M_EGOV = "Elektron hukumat va bulutli texnologiyalar: 8-sinf (2020); 11-sinf darsligi"
M_NET = "Tarmoq uskunalari va kommutatsiya: 10–11-sinf, Cambridge (2023)"
M_PED = "Mavlonova, Umumiy pedagogika, III, VII–VIII boblar; Pedagogik mahorat jurnali 2025-8"

Q = []


def Y(sec, top, lvl, q, right, wrong, e, m):
    Q.append(dict(t='Y1', sec=sec, top=top, lvl=lvl, q=q, right=right, wrong=wrong, e=e, m=m))


def Y2(sec, top, q, pairs, e, m):
    Q.append(dict(t='Y2', sec=sec, top=top, lvl="Qo'llash", q=q, pairs=pairs, e=e, m=m))


def Y3(sec, top, q, order, e, m):
    Q.append(dict(t='Y3', sec=sec, top=top, lvl='Bilish', q=q, order=order, e=e, m=m))


A = "Qo'llash"; B = 'Bilish'; MU = 'Mulohaza'
XOS = ['aniqlik', 'ommaviylik', 'tushunarlilik', 'natijaviylik', 'diskretlik']

# ---------------- Algoritm xossalari va turlari ----------------
def ax(q, r, e, lvl=A):
    Y(S3, T_ALG, lvl, q, r, [x for x in XOS if x != r], e, M_ALG)

ax("Taom retseptida «tuzni ta'bga ko'ra qo'shing» deb yozilgan. Bu ko'rsatma algoritmning qaysi xossasiga zid?", 'aniqlik',
   "Aniqlik – har bir buyruq bir ma'noli bo'lishi kerak. «Ta'bga ko'ra» har xil ijrochida har xil bajariladi.")
ax("Algoritm faqat 12 va 18 sonlarining EKUBini topadi, boshqa sonlar uchun ishlatib bo'lmaydi. Algoritmning qaysi xossasi yetishmaydi?", 'ommaviylik',
   "Ommaviylik – algoritm bir turdagi masalalarning butun sinfi uchun (istalgan boshlang'ich ma'lumotlar bilan) yaroqli bo'lishi.")
ax("Robot ijrochisi uchun tuzilgan dasturda «devordan sakrab o't» buyrug'i bor, lekin robotning buyruqlar tizimida bunday buyruq yo'q. Qaysi xossa buzilgan?", 'tushunarlilik',
   "Tushunarlilik – algoritmda faqat ijrochining buyruqlar tizimiga kiradigan buyruqlar ishlatilishi kerak.")
ax("x ← 1; TOKI x > 0 BAJAR x ← x + 1. Bu algoritm qaysi xossaga ega emas?", 'natijaviylik',
   "x doim musbat bo'lib qoladi, sikl hech qachon tugamaydi. Natijaviylik – algoritm chekli qadamdan so'ng natija berishi.")
ax("Algoritm bir-biridan ajralgan, ketma-ket bajariladigan alohida qadamlardan tashkil topgan. Bu qaysi xossa?", 'diskretlik',
   "Diskretlik – algoritmning alohida (uzlukli) qadamlarga bo'linishi; keyingi qadam oldingisi tugagach bajariladi.", B)
ax("Kvadrat tenglamani yechish algoritmi a ≠ 0 bo'lgan istalgan a, b, c koeffitsiyentlar uchun ishlaydi. Bu algoritmning qaysi xossasini ko'rsatadi?", 'ommaviylik',
   "Bitta algoritm cheksiz ko'p tenglamalar (masalalar sinfi) uchun yaroqli – bu ommaviylik.")
ax("Ko'rsatmada «sonni bir necha marta 2 ga ko'paytiring» deyilgan. Ijrochi necha marta ko'paytirishni bilmaydi. Qaysi xossa buzilgan?", 'aniqlik',
   "«Bir necha marta» noaniq; har bir qadam qat'iy belgilangan bo'lishi kerak – aniqlik xossasi.")

ALG_T = ['chiziqli', 'tarmoqlanuvchi', 'takrorlanuvchi', 'rekursiv']
def at(q, r, e, lvl=A):
    Y(S3, T_ALG, lvl, q, r, [x for x in ALG_T if x != r], e, M_ALG)

at("«Uyg'onish → yuvinish → nonushta → maktabga borish» – amallar har doim shu tartibda bir martadan bajariladi. Bu qanday algoritm?", 'chiziqli',
   "Shart va takrorlashsiz, amallar ketma-ket bir martadan bajariladi – chiziqli algoritm.")
at("«Agar yomg'ir yog'ayotgan bo'lsa, soyabon ol, aks holda kepka kiy.» Bu qanday algoritm?", 'tarmoqlanuvchi',
   "Shartga qarab ikki yo'ldan biri tanlanadi – tarmoqlanuvchi algoritm.")
at("O'qituvchi «barcha daftarlar tekshirilmaguncha navbatdagi daftarni olib tekshir» qoidasi bo'yicha ishlaydi. Bu qanday algoritm?", 'takrorlanuvchi',
   "Bir xil amallar shart bajarilguncha qayta-qayta bajariladi – takrorlanuvchi (siklik) algoritm.")
at("Faktorialni hisoblash algoritmi n! = n · (n − 1)! qoidasi bo'yicha o'zini o'zi chaqiradi. Bu qanday algoritm?", 'rekursiv',
   "Algoritm o'z ichida o'zini (kichikroq qiymat bilan) chaqiradi – rekursiv algoritm.")

Y(S3, T_ALG, B, "Sikl tanasi kamida bir marta, albatta, bajariladigan sikl qaysi?", "sharti keyin tekshiriladigan sikl (postshartli)",
  ["sharti oldin tekshiriladigan sikl (preshartli)", "parametrli sikl (for), takrorlar soni 0 bo'lganda", "ichma-ich sikl"],
  "Postshartli siklda avval tana bajariladi, keyin shart tekshiriladi. Preshartli siklda shart birinchi tekshirilgani uchun tana bir marta ham bajarilmasligi mumkin.", M_ALG)
Y(S3, T_ALG, A, "Sharti oldin tekshiriladigan sikl (TOKI ... BAJAR) tanasi necha marta bajarilishi mumkin?", "0 yoki undan ko'p marta",
  ["kamida 1 marta", "aniq 1 marta", "faqat juft son marta"],
  "Agar shart boshidanoq yolg'on bo'lsa, tana bir marta ham bajarilmaydi. Shuning uchun preshartli sikl 0 marta ham bajarilishi mumkin.", M_ALG)
Y(S3, T_ALG, A, "Takrorlar soni oldindan ma'lum bo'lsa (masalan, 30 o'quvchining bahosini kiritish), qaysi sikl turini tanlash qulay?", "parametrli sikl (for / «SIKL i ← 1 DAN 30 GACHA»)",
  ["sharti oldin tekshiriladigan sikl (while)", "cheksiz sikl", "tarmoqlanish (agar ... u holda)"],
  "Takrorlar soni ma'lum bo'lganda hisoblagichli (parametrli) sikl ishlatiladi; while odatda takrorlar soni noma'lum bo'lganda qo'llanadi.", M_ALG)
Y(S3, T_ALG, A, "Tashqi sikl 4 marta, uning ichidagi sikl 5 marta takrorlanadi. Ichki sikl tanasi jami necha marta bajariladi?", "20", ["9", "5", "45"],
  "Tashqi siklning har bir aylanishida ichki sikl to'liq bajariladi: 4 · 5 = 20.", M_ALG)
Y(S3, T_ALG, B, "«Agar ... u holda ...» ko'rinishidagi, «aks holda» qismi bo'lmagan tarmoqlanish qanday ataladi?", "to'liqmas (qisqa) tarmoqlanish",
  ["to'liq tarmoqlanish", "tanlash (case) operatori", "postshartli sikl"],
  "«Aks holda» qismi yo'q bo'lsa, shart yolg'on bo'lganda hech narsa bajarilmaydi – to'liqmas tarmoqlanish.", M_ALG)
Y(S3, T_ALG, B, "Algoritmni geometrik shakllar (oval, to'rtburchak, romb, parallelogramm) va strelkalar yordamida tasvirlash usuli qanday ataladi?", "blok-sxema",
  ["psevdokod", "so'zli (og'zaki) tasvirlash", "dastur kodi"], "Blok-sxemada har bir amal turi o'z shakliga ega, bajarilish tartibi strelkalar bilan ko'rsatiladi.", M_ALG)
Y(S3, T_ALG, B, "Tabiiy til so'zlari va dasturlash tiliga o'xshash tuzilmalar (AGAR, TOKI, SIKL) aralashib yoziladigan, kompyuter bajarmaydigan algoritm yozuvi qanday ataladi?", "psevdokod",
  ["blok-sxema", "mashina kodi", "rostlik jadvali"], "Psevdokod – algoritmni odam uchun qulay, lekin tuzilmali shaklda yozish usuli; u kompilyatsiya qilinmaydi.", M_ALG)
Y(S3, T_ALG, B, "Ijrochining buyruqlar tizimi (IBT) nima?", "ijrochi bajara oladigan barcha buyruqlar to'plami",
  ["ijrochi uchun yozilgan bitta dastur", "algoritmning blok-sxemasi", "ijrochining xotirasi hajmi"],
  "Har bir ijrochi faqat o'z buyruqlar tizimidagi buyruqlarni tushunadi; algoritm shu buyruqlardan tuziladi.", M_ALG)
Y(S3, T_ALG, MU, "Quyidagi ko'rsatmalardan qaysi biri algoritm bo'la olmaydi?", "«Oshni mazali qilib pishir»",
  ["«Choynakka suv quy, qaynat, 2 qoshiq choy sol, 5 daqiqa damla»", "«Ikki sonni kirit, ularni qo'sh, natijani chiqar»", "«Sonni 10 ga bo'l, qoldiqni yoz, butun qismni yangi son deb ol, son 0 bo'lguncha takrorla»"],
  "Unda aniq qadamlar yo'q, «mazali» noaniq tushuncha – aniqlik va diskretlik xossalari bajarilmaydi.", M_ALG)
Y2(S3, T_ALG, "Algoritm xossalarini ularning ta'riflari bilan moslashtiring.",
   [('Diskretlik', "alohida, ketma-ket qadamlardan iborat bo'lishi"), ('Aniqlik', "har bir buyruq bir ma'noli tushunilishi"),
    ('Natijaviylik', "chekli qadamdan so'ng natijaga olib kelishi"), ('Ommaviylik', "bir turdagi masalalar sinfi uchun yaroqliligi")],
   "Diskretlik – qadamlar; aniqlik – bir ma'nolilik; natijaviylik – chekli vaqtda natija; ommaviylik – umumiylik.", M_ALG)
Y3(S3, T_ALG, "Masalani kompyuterda yechish bosqichlarini to'g'ri tartibda joylashtiring.",
   ["Masalaning qo'yilishi", "Matematik model tuzish", "Algoritm tuzish", "Dastur yozish", "Dasturni sinash (testlash) va natijani tahlil qilish"],
   "Avval masala aniqlanadi, so'ng model va algoritm tuziladi, keyin dastur yoziladi va sinab ko'riladi.", M_ALG)

# ---------------- Blum taksonomiyasi va baholash ----------------
BL = ['Eslab qolish', 'Tushunish', "Qo'llash", 'Tahlil qilish', 'Baholash', 'Yaratish']
T_BL = 'Blum taksonomiyasi va baholash'
def bl(task, r, e):
    Y(S10, T_BL, A, f"Topshiriq: «{task}». Bu topshiriq Blum taksonomiyasining (qayta ko'rilgan) qaysi darajasiga mos?", r,
      random.Random(task).sample([x for x in BL if x != r], 3), e, M_BLUM)

bl("HTML hujjatining asosiy teglarini sanab bering", 'Eslab qolish', "Ma'lumotni xotiradan qayta tiklash – eslab qolish darajasi.")
bl("Yulduz topologiyasi qanday ishlashini o'z so'zlaringiz bilan tushuntiring", 'Tushunish', "O'z so'zi bilan izohlash – tushunish darajasi.")
bl("Berilgan baholar jadvali uchun «5» lar sonini hisoblaydigan COUNTIF formulasini yozing", "Qo'llash", "O'rganilgan qoidani yangi aniq vaziyatda ishlatish – qo'llash.")
bl("Dastur nega noto'g'ri natija berayotganini aniqlang va xato qaysi qatorda ekanini ko'rsating", 'Tahlil qilish', "Butunni qismlarga ajratib, sabab va bog'lanishni topish – tahlil.")
bl("Ikki maktab saytini qulaylik mezonlari bo'yicha solishtirib, qaysi biri yaxshiroq ekanini asoslang", 'Baholash', "Mezon asosida xulosa chiqarish va uni asoslash – baholash.")
bl("Maktab kutubxonasi uchun ma'lumotlar bazasi loyihasini ishlab chiqing", 'Yaratish', "Yangi, original mahsulot loyihalash – yaratish (eng yuqori daraja).")
Y(S10, T_BL, B, "«Taqqoslang, farqlang, tasniflang, sababini aniqlang» fe'llari Blum taksonomiyasining qaysi darajasiga xos?", 'Tahlil qilish',
  ['Eslab qolish', "Qo'llash", 'Yaratish'], "Bu fe'llar butunni qismlarga ajratish va bog'lanishlarni topishni talab qiladi – tahlil.", M_BLUM)
Y(S10, T_BL, B, "«Loyihalang, ishlab chiqing, yangi variant taklif qiling» fe'llari qaysi darajaga xos?", 'Yaratish',
  ['Tushunish', 'Tahlil qilish', 'Eslab qolish'], "Yangi mahsulot yoki g'oya yaratish – qayta ko'rilgan taksonomiyadagi eng yuqori daraja.", M_BLUM)
BAH = ['diagnostik baholash', 'formativ baholash', 'summativ baholash', "o'zaro baholash"]
def bh(q, r, e):
    Y(S10, T_BL, A, q, r, [x for x in BAH if x != r], e, M_BLUM)
bh("Chorak boshida o'qituvchi o'quvchilar qaysi mavzularni bilishini aniqlash uchun qisqa test o'tkazdi va rejasini shunga moslashtirdi. Bu qaysi baholash?", 'diagnostik baholash',
   "O'qitishdan oldin boshlang'ich bilimni aniqlash – diagnostik baholash.")
bh("Dars davomida o'qituvchi rangli kartochkalar bilan o'quvchilar mavzuni tushunganini tekshirib, tushuntirishni o'zgartirdi. Bu qaysi baholash?", 'formativ baholash',
   "Jarayonda qayta aloqa berish va o'qitishni moslashtirish – formativ baholash.")
bh("Bo'lim yakunida nazorat ishi o'tkazilib, natija jurnalga ball sifatida qo'yildi. Bu qaysi baholash?", 'summativ baholash',
   "Ma'lum bosqich yakunidagi natijani qayd etish – summativ (yakuniy) baholash.")
bh("O'quvchilar rubrika asosida bir-birining loyiha ishini baholab, tavsiya yozishdi. Bu qaysi baholash?", "o'zaro baholash",
   "O'quvchilar bir-birini baholaydi – o'zaro baholash (u formativ maqsadda ishlatiladi).")
Y(S10, T_BL, B, "Rubrika nima?", "har bir mezon bo'yicha bajarilish darajalari tavsiflangan baholash jadvali",
  ["faqat to'g'ri javoblar kaliti", "o'quvchilar reytingi ro'yxati", "dars rejasi shakli"],
  "Rubrikada mezonlar va har bir daraja uchun aniq tavsif bo'ladi; u baholashni shaffof qiladi.", M_BLUM)
Y(S10, T_BL, A, "Mezonli baholashda o'quvchi natijasi nima bilan solishtiriladi?", "oldindan belgilangan va o'quvchiga ma'lum bo'lgan mezonlar bilan",
  ["sinfdagi boshqa o'quvchilarning natijalari bilan", "o'qituvchining shaxsiy fikri bilan", "o'tgan yilgi sinf o'rtachasi bilan"],
  "Mezonli baholash – natijani normaga emas, aniq mezonlarga solishtirish.", M_BLUM)
Y(S10, T_BL, A, "Dars oxirida o'quvchilar kartochkaga «bugun nimani o'rgandim va nima tushunarsiz qoldi» deb yozib topshirishdi. Bu usul qanday ataladi?", "chiqish chiptasi (exit ticket)",
  ["summativ test", "aqliy hujum", "klaster"], "Chiqish chiptasi – formativ baholash va refleksiya usuli; o'qituvchi keyingi darsni shunga qarab rejalashtiradi.", M_BLUM)
Y(S10, T_BL, B, "Formativ baholashning asosiy maqsadi nima?", "o'qitish jarayonini yaxshilash uchun qayta aloqa berish",
  ["chorak bahosini chiqarish", "o'quvchilarni reytingga ajratish", "attestatsiya hujjatlarini to'ldirish"],
  "Formativ baholash «o'rganish uchun baholash»: maqsad – xatolarni vaqtida ko'rsatish va o'qitishni moslashtirish.", M_BLUM)
Y2(S10, T_BL, "Topshiriqlarni Blum taksonomiyasi darajalari bilan moslashtiring.",
   [("Kompyuter qurilmalarining nomlarini sanash", 'Eslab qolish'), ("Python'da berilgan sonlarning o'rtachasini hisoblovchi dastur yozish", "Qo'llash"),
    ("Ikki algoritmning samaradorligini solishtirib, yaxshisini asoslash", 'Baholash'), ("Sinf uchun o'yin-viktorina ilovasini loyihalash", 'Yaratish')],
   "Sanash – eslab qolish; dastur yozish – qo'llash; asoslab solishtirish – baholash; yangi mahsulot – yaratish.", M_BLUM)

# ---------------- SMM, CMS, LMS, MOOC, frilans ----------------
DS = ['SMM', 'CMS', 'LMS', 'MOOC']
def ds(q, r, e, w=None):
    Y(S7, T_SEC, A, q, r, w or [x for x in DS if x != r] , e, M_SMM)
ds("Maktab sayti dasturchisiz, tayyor shablon va boshqaruv paneli orqali yangilanadi: o'qituvchilar yangilik va rasm qo'shadi. Bunday tizim qanday ataladi?", 'CMS',
   "CMS (Content Management System) – kontentni boshqarish tizimi: sahifalarni kod yozmasdan yaratish va tahrirlash imkonini beradi.")
ds("O'qituvchi tizimda kurs yaratadi, topshiriq beradi, o'quvchilar ishini tekshiradi va elektron jurnal yuritadi. Bu qanday tizim?", 'LMS',
   "LMS (Learning Management System) – o'quv jarayonini boshqarish tizimi.")
ds("Moodle platformasi qaysi turdagi tizimga kiradi?", 'LMS', "Moodle – ochiq kodli o'quv boshqaruv tizimi (LMS).")
ds("WordPress va Joomla qanday tizimlarga misol bo'ladi?", 'CMS', "WordPress, Joomla, Drupal – kontentni boshqarish tizimlari (CMS).")
ds("Coursera va edX platformalaridagi minglab tinglovchiga mo'ljallangan ochiq onlayn kurslar qanday ataladi?", 'MOOC',
   "MOOC (Massive Open Online Course) – ommaviy ochiq onlayn kurslar.")
ds("Kompaniya Instagram va Telegram'dagi sahifalari uchun kontent-reja tuzib, reklama orqali mijoz jalb qiladi. Bu faoliyat qanday ataladi?", 'SMM',
   "SMM (Social Media Marketing) – ijtimoiy tarmoqlar orqali marketing.")
ds("Google Classroom qaysi turdagi xizmatga kiradi?", 'LMS', "Google Classroom – topshiriq berish, tekshirish va baholash uchun o'quv boshqaruv tizimi (LMS).")
Y(S7, T_SEC, B, "Upwork, Fiverr va Freelancer.com saytlari nima uchun ishlatiladi?", "frilanserlar buyurtmachilardan masofaviy ish topishi uchun",
  ["veb-sayt kontentini boshqarish uchun", "onlayn kurslarda o'qish uchun", "maktab elektron jurnali uchun"],
  "Bular frilans platformalari: mustaqil mutaxassislar loyiha asosida masofaviy ish oladi.", M_SMM)
Y(S7, T_SEC, A, "Quyidagilardan qaysi biri SMM mutaxassisining vazifasiga kirmaydi?", "server uskunalarini sozlash",
  ["kontent-reja tuzish", "auditoriya bilan izohlar orqali muloqot qilish", "reklama natijalarini tahlil qilish"],
  "SMM – ijtimoiy tarmoqlarda kontent, auditoriya va reklama bilan ishlash. Server sozlash – tizim administratorining ishi.", M_SMM)
Y(S7, T_SEC, B, "MOOC qisqartmasidagi birinchi «M» harfi nimani bildiradi?", "Massive – ommaviy (cheklanmagan sondagi tinglovchi)",
  ["Mobile – mobil", "Modular – modulli", "Managed – boshqariladigan"], "Massive Open Online Course – ommaviy ochiq onlayn kurs.", M_SMM)
Y(S7, T_SEC, A, "Frilanser buyurtmachiga o'z malakasini ko'rsatish uchun nima tayyorlaydi?", "portfolio – bajarilgan ishlar namunalari to'plami",
  ["kontent-reja", "LMS kursi", "rubrika"], "Portfolio buyurtmachiga avvalgi ishlar sifatini ko'rsatadi; frilansda ishonch shu orqali quriladi.", M_SMM)
Y(S7, T_SEC, A, "SMM'da reklamani faqat ma'lum yoshdagi, ma'lum hududdagi va qiziqishdagi foydalanuvchilarga ko'rsatish qanday ataladi?", "targeting (maqsadli auditoriyaga yo'naltirish)",
  ["spam", "kontent-reja", "domen"], "Targeting reklama byudjetini aynan kerakli auditoriyaga sarflash imkonini beradi.", M_SMM)
Y(S7, T_SEC, A, "Frilans platformasida to'lov buyurtmachi ishni qabul qilguncha platformaning o'zida saqlanadi. Bu nima uchun kerak?", "ikkala tomonni aldovdan himoya qilish uchun (xavfsiz to'lov)",
  ["soliqni kamaytirish uchun", "ish tezroq bajarilishi uchun", "reyting oshishi uchun"],
  "Xavfsiz to'lov (escrow): buyurtmachi pulni oldindan kiritadi, frilanser ishni topshirgach pul unga o'tkaziladi.", M_SMM)
Y2(S7, T_SEC, "Tizim turlarini ularning vazifasi bilan moslashtiring.",
   [('SMM', 'ijtimoiy tarmoqlar orqali marketing'), ('CMS', 'sayt kontentini kod yozmasdan boshqarish'), ('LMS', "o'quv kurslari, topshiriqlar va baholashni boshqarish"), ('MOOC', 'ommaviy ochiq onlayn kurslar')],
   "SMM – marketing; CMS – kontent; LMS – o'quv jarayoni; MOOC – ochiq onlayn kurslar.", M_SMM)

# ---------------- Grafika: rastr, vektor, formatlar ----------------
Y(S5, T_GR, A, "Rasm kattalashtirilganda chetlari zinapoyasimon bo'lib, alohida kvadratchalar ko'rina boshladi. Bu qanday grafika?", 'rastr grafika',
  ['vektor grafika', 'fraktal grafika', 'uch o\'lchamli grafika'], "Rastr tasvir piksellardan iborat; kattalashtirilganda piksellar ko'rinib qoladi.", M_GR)
Y(S5, T_GR, A, "Maktab logotipi ham vizitkada, ham katta bannerda sifatini yo'qotmasdan chop etilishi kerak. Qaysi grafika turida chizish to'g'ri?", 'vektor grafika',
  ['rastr grafika', 'BMP formatida', 'JPEG formatida, eng past sifatda'], "Vektor tasvir formulalar (chiziq, egri chiziq) bilan saqlanadi va istalgan o'lchamga sifatsiz kattalashtiriladi.", M_GR)
FM = ['JPEG', 'PNG', 'GIF', 'SVG', 'BMP']
def fm(q, r, e):
    Y(S5, T_GR, A, q, r, [x for x in FM if x != r][:3] if r != 'JPEG' else ['PNG', 'GIF', 'SVG'], e, M_GR)
fm("Fotosuratni Internetga kichik hajmda joylash kerak, sifatning biroz yo'qolishi muhim emas. Qaysi format eng mos?", 'JPEG', "JPEG yo'qotishli siqish ishlatadi va fotosuratlar uchun kichik hajm beradi.")
fm("Logotip shaffof (fonsiz) bo'lishi va siqilganda sifat yo'qolmasligi kerak (rastr). Qaysi format mos?", 'PNG', "PNG – yo'qotishsiz siqish va shaffoflik (alfa-kanal) qo'llab-quvvatlanadi.")
fm("Qisqa harakatlanuvchi tasvir (oddiy animatsiya) uchun, 256 tagacha rangli format qaysi?", 'GIF', "GIF ko'pi bilan 256 rangli palitra va kadrli animatsiyani qo'llaydi.")
fm("Veb-sahifadagi ikonka brauzerda istalgan o'lchamda tiniq ko'rinishi uchun qaysi vektor formatda saqlanadi?", 'SVG', "SVG – XML asosidagi vektor format, brauzerlar uni bevosita chizadi.")
Y(S5, T_GR, B, "Quyidagi dasturlardan qaysi biri vektor grafika muharriri?", 'CorelDRAW', ['Paint', 'Adobe Photoshop', 'GIMP'],
  "CorelDRAW (shuningdek Inkscape, Illustrator) – vektor muharrirlar; Paint, Photoshop, GIMP – rastr muharrirlar.", M_GR)
Y(S5, T_GR, B, "Vektor tasvir nimalardan tashkil topadi?", "geometrik obyektlar (chiziq, egri chiziq, aylana) va ularning tavsifidan",
  ["piksellar to'ridan", "faqat matndan", "tovush signallaridan"], "Vektor grafikada har bir obyekt matematik tavsif (koordinata, rang, qalinlik) bilan saqlanadi.", M_GR)
Y(S5, T_GR, B, "Tasvir o'lchamlari bir xil bo'lganda, qaysi holatda rastr fayl hajmi kattaroq bo'ladi?", "rang chuqurligi (bitlar soni) katta bo'lganda",
  ["rasm vektor formatga o'tkazilganda", "rasm qora-oq bo'lganda", "rasm nomi uzun bo'lganda"],
  "Siqilmagan rastr hajmi = piksellar soni × rang chuqurligi. Rang chuqurligi oshsa, hajm ham oshadi.", M_GR)
Y(S5, T_GR, B, "Printer yoki skanerning ruxsat etish qobiliyati odatda qanday birlikda o'lchanadi?", "dpi – bir dyuymdagi nuqtalar soni",
  ["Gs – gerts", "bit/s", "fps – sekundiga kadrlar"], "dpi (dots per inch) – 1 dyuym uzunlikdagi nuqtalar soni; qancha katta bo'lsa, tasvir shuncha aniq.", M_GR)
Y2(S5, T_GR, "Grafik formatlarni ularning xususiyati bilan moslashtiring.",
   [('JPEG', "yo'qotishli siqish, fotosuratlar uchun"), ('PNG', "yo'qotishsiz siqish va shaffoflik"), ('GIF', '256 rang va oddiy animatsiya'), ('SVG', 'vektor format, istalgan o\'lchamda tiniq')],
   "JPEG – foto; PNG – shaffoflik; GIF – animatsiya; SVG – vektor.", M_GR)

# ---------------- Axborot tushunchasi va xossalari ----------------
XA = ['dolzarblik', 'ishonchlilik', "to'liqlik", 'tushunarlilik', 'foydalilik']
def xa(q, r, e):
    Y(S1, T_AX, A, q, r, random.Random(q).sample([x for x in XA if x != r], 3), e, M_AX)
xa("Sayohatga chiqayotgan oila kechagi ob-havo ma'lumotiga qarab kiyim tanladi. Bu axborotning qaysi xossasi yetishmaydi?", 'dolzarblik',
   "Dolzarblik – axborotning hozirgi vaqtga mosligi. Kechagi prognoz bugun uchun eskirgan.")
xa("Ijtimoiy tarmoqda manbasi ko'rsatilmagan, tekshirilmagan «yangilik» tarqaldi. Bu axborotning qaysi xossasiga shubha tug'diradi?", 'ishonchlilik',
   "Ishonchlilik (haqqoniylik) – axborot haqiqatni buzmasdan aks ettirishi. Manbasiz xabar ishonchli emas.")
xa("Avtobus jadvalida faqat jo'nash vaqtlari bor, qaysi bekatlarda to'xtashi yozilmagan. Axborotning qaysi xossasi yetishmaydi?", "to'liqlik",
   "To'liqlik – qaror qabul qilish uchun yetarli ma'lumot bo'lishi.")
xa("Qo'llanma foydalanuvchi bilmaydigan tilda va murakkab atamalar bilan yozilgan. Qaysi xossa buzilgan?", 'tushunarlilik',
   "Tushunarlilik – axborot qabul qiluvchi uchun tushunarli tilda berilishi.")
xa("Bir xil axborot dasturchi uchun juda muhim, oshpaz uchun esa ahamiyatsiz. Bu axborotning qaysi xossasi nisbiy ekanini ko'rsatadi?", 'foydalilik',
   "Foydalilik (qimmatlilik) – axborotning qabul qiluvchi ehtiyojiga mosligi; u har kim uchun turlicha.")
AJ = ["to'plash", 'saqlash', 'qayta ishlash', 'uzatish']
def aj(q, r, e):
    Y(S1, T_AX, A, q, r, [x for x in AJ if x != r], e, M_AX)
aj("O'quvchilar baholarini kamayish tartibida saralash qaysi axborot jarayoniga kiradi?", 'qayta ishlash', "Saralash, hisoblash, tahlil – axborotni qayta ishlash.")
aj("Hujjatlarni arxivda yoki bulutli diskda uzoq muddat asrash qaysi axborot jarayoni?", 'saqlash', "Axborotni keyinchalik foydalanish uchun asrash – saqlash.")
aj("Sinf rahbari ota-onalarga Telegram orqali e'lon yubordi. Bu qaysi axborot jarayoni?", 'uzatish', "Axborotni manbadan qabul qiluvchiga yetkazish – uzatish.")
aj("O'qituvchi so'rovnoma o'tkazib, o'quvchilarning qiziqishlari haqida ma'lumot yig'di. Bu qaysi jarayon?", "to'plash", "Ma'lumotlarni yig'ish (kuzatish, so'rov, o'lchash) – to'plash.")
Y(S1, T_AX, MU, "Termometr «38,5» ni ko'rsatdi; shifokor buni ko'rib, bemorda isitma borligini aniqladi va davolash usulini tanladi. «Bemorda isitma bor» degan xulosa nima hisoblanadi?", 'axborot',
  ["ma'lumot (xom fakt)", 'signal', 'shovqin'],
  "«38,5» – qayd etilgan ma'lumot. Unga ma'no berilib, «isitma bor» deb talqin qilinganda u axborotga aylanadi; tajriba asosida davolash usulini tanlash – bilim.", M_AX)

# ---------------- Mualliflik huquqi ----------------
CC = ['CC BY', 'CC BY-NC', 'CC BY-ND', 'CC BY-SA']
def cc(q, r, e):
    Y(S1, T_AX, A, q, r, [x for x in CC if x != r], e, M_MU)
cc("Rasmni istalgan maqsadda (tijoriy ham), o'zgartirib ishlatish mumkin, faqat muallifni ko'rsatish shart. Bu qaysi Creative Commons litsenziyasi?", 'CC BY',
   "BY – muallifni ko'rsatish; boshqa cheklov yo'q.")
cc("Musiqani muallifini ko'rsatgan holda ishlatish mumkin, lekin pul ishlash (tijoriy) maqsadida emas. Qaysi litsenziya?", 'CC BY-NC', "NC (NonCommercial) – tijoriy bo'lmagan foydalanish.")
cc("Maqolani tarqatish mumkin, lekin uni o'zgartirish yoki qayta ishlash taqiqlangan. Qaysi litsenziya?", 'CC BY-ND', "ND (NoDerivatives) – hosila asar yaratish mumkin emas.")
cc("Asarni o'zgartirish mumkin, lekin yangi asar ham aynan shu litsenziya bilan tarqatilishi shart. Qaysi litsenziya?", 'CC BY-SA', "SA (ShareAlike) – hosila asar ham shu shartlarda tarqatiladi.")
Y(S1, T_AX, A, "O'quvchi Internetdagi maqolani o'z nomidan referat qilib topshirdi. Bu qanday holat?", 'plagiat',
  ["iqtibos keltirish", "ochiq litsenziyadan foydalanish", "parafraz qilish"], "Birovning ishini manbasiz o'zinikidek taqdim etish – plagiat.", M_MU)
Y(S1, T_AX, A, "Dastur 30 kun bepul sinab ko'rish uchun beriladi, keyin foydalanishni davom ettirish uchun to'lov talab qiladi. Bu qanday dastur?", 'shareware (shartli bepul)',
  ['freeware (bepul)', 'ochiq kodli (open source)', 'jamoat mulki (public domain)'], "Shareware – sinov muddati yoki cheklangan imkoniyatlar bilan tarqatiladi.", M_MU)
Y(S1, T_AX, B, "Ochiq kodli (open source) dasturning asosiy xususiyati nima?", "manba kodi ochiq: uni o'rganish, o'zgartirish va tarqatish mumkin (litsenziya shartlari bilan)",
  ["har doim pullik bo'ladi", "faqat bitta kompyuterga o'rnatiladi", "litsenziyasi umuman bo'lmaydi"],
  "Ochiq kodli dasturlar (Linux, LibreOffice, Moodle) GPL, MIT kabi litsenziyalar asosida tarqatiladi.", M_MU)
Y(S1, T_AX, A, "O'qituvchi taqdimotiga Internetdan rasm qo'ymoqchi. Qaysi yo'l to'g'ri?", "litsenziyasini tekshirib, ruxsat berilgan rasmni manbasi bilan ishlatish",
  ["har qanday rasmni olib ishlatish, chunki u Internetda bor", "rasmdan suv belgisini o'chirib ishlatish", "rasmni biroz o'zgartirib, o'ziniki deb ko'rsatish"],
  "Internetdagi asar ham mualliflik huquqi bilan himoyalangan; ochiq litsenziya (masalan, CC) yoki ruxsat bo'lsa, manba ko'rsatilib ishlatiladi.", M_MU)

# ---------------- Dars turlari va shakllari ----------------
T_DT = 'Dars turlari va shakllari'
Y(S10, T_DT, A, "Darsda o'tgan mavzu so'raldi, yangi mavzu tushuntirildi, mustahkamlandi va uyga vazifa berildi. Bu qanday dars turi?", 'aralash (kombinatsiyalashgan) dars',
  ['yangi bilim beruvchi dars', 'nazorat darsi', 'takrorlash-umumlashtirish darsi'], "Bir darsda bir nechta didaktik maqsad birlashgan – aralash dars; maktabda eng ko'p tarqalgan tur.", M_DARS)
Y(S10, T_DT, A, "Informatika va matematika o'qituvchilari «Sanoq sistemalari» mavzusida darsni birgalikda o'tkazdi. Bu qanday dars?", 'binar (integratsiyalashgan) dars',
  ['dars-sayohat', 'dars-konferensiya', 'individual dars'], "Binar dars – ikki fan va odatda ikki o'qituvchi ishtirokida o'tadigan integratsiyalashgan dars.", M_DARS)
Y(S10, T_DT, A, "O'quvchilar yangi mavzuni uyda video-dars orqali o'rganadi, sinfda esa o'qituvchi bilan masalalar yechadi. Bu qanday yondashuv?", "teskari sinf (flipped classroom)",
  ["an'anaviy ma'ruza", 'dars-o\'yin', 'frontal so\'rov'], "Teskari sinfda nazariya uyda, amaliyot sinfda bajariladi.", M_DARS)
Y(S10, T_DT, A, "Bo'lim yakunida o'qituvchi barcha mavzularni bog'lab, jadval-sxema tuzdirdi va bilimlarni tizimlashtirdi. Bu qanday dars?", 'takrorlash-umumlashtirish darsi',
  ['yangi bilim beruvchi dars', 'binar dars', 'dars-sayohat'], "Maqsad – o'tilgan bilimlarni takrorlash va tizimlashtirish.", M_DARS)
Y(S10, T_DT, B, "Sinf-dars tizimining asoschisi kim?", 'Yan Amos Komenskiy', ['Jan-Jak Russo', 'Benjamin Blum', 'Lev Vygotskiy'],
  "Ya.A. Komenskiy «Buyuk didaktika» asarida sinf-dars tizimini asoslab bergan.", M_DARS)
SH = ['frontal', 'guruhli', 'individual', 'juftlikda']
def sh(q, r, e):
    Y(S10, T_DT, A, q, r, [x for x in SH if x != r], e, M_DARS)
sh("O'qituvchi butun sinf bilan bir vaqtda ishlaydi: hamma bir xil topshiriqni bajaradi. Bu qanday o'qitish shakli?", 'frontal', "Butun sinf bilan bir vaqtda, umumiy topshiriq – frontal shakl.")
sh("O'quvchilar 4–5 kishilik jamoalarga bo'linib, har bir jamoa umumiy loyiha ustida ishlaydi. Bu qanday shakl?", 'guruhli', "Kichik guruhlarda hamkorlikda ishlash – guruhli shakl.")
sh("Har bir o'quvchi o'z darajasiga mos alohida kartochka bilan mustaqil ishlaydi. Bu qanday shakl?", 'individual', "Har kim o'z topshirig'ini mustaqil bajaradi – individual shakl (differensial yondashuv).")

# ---------------- Fishing, vishing, ijtimoiy muhandislik ----------------
FV = ['fishing', 'vishing', 'smishing', 'DDoS-hujum']
def fv(q, r, e):
    Y(S7, T_SEC, A, q, r, [x for x in FV if x != r], e, M_FISH)
fv("«Bankdan» qo'ng'iroq qilgan odam kartangiz bloklanishini aytib, SMS orqali kelgan kodni so'radi. Bu qanday firibgarlik?", 'vishing', "Vishing (voice phishing) – telefon qo'ng'irog'i orqali firibgarlik.")
fv("Telefonga «Siz 5 mln so'm yutdingiz, olish uchun havolaga o'ting» degan SMS keldi. Bu qanday hujum?", 'smishing', "Smishing – SMS orqali fishing.")
fv("Elektron pochtaga bankning saytiga juda o'xshash sahifaga havola keldi, u yerda login va parol so'ralmoqda. Bu qanday hujum?", 'fishing', "Fishing – soxta xat va sayt orqali maxfiy ma'lumotlarni o'g'irlash.")
Y(S7, T_SEC, A, "Quyidagi belgilardan qaysi biri saytning soxta (fishing) ekanidan dalolat beradi?", "domen nomi asl saytnikiga o'xshash, lekin bitta harfi boshqa (masalan, paypa1.com)",
  ["manzil https bilan boshlanadi", "saytda aloqa telefoni ko'rsatilgan", "sahifa tez yuklanadi"],
  "Firibgarlar asl domenga o'xshash nomlar ro'yxatdan o'tkazadi. https faqat ulanish shifrlanganini bildiradi, sayt egasi halolligini emas.", M_FISH)
Y(S7, T_SEC, A, "Xatda «Shoshilinch! 24 soat ichida tasdiqlamasangiz, hisobingiz o'chiriladi» deb yozilgan. Bu nimaning belgisi?", "psixologik bosim – ijtimoiy muhandislik (fishing) usuli",
  ["xizmatning rasmiy talabi", "spam-filtr xatosi", "virusning o'chirilgani"], "Shoshiltirish va qo'rqitish odamni o'ylamasdan harakat qilishga undaydi – fishingning tipik belgisi.", M_FISH)
Y(S7, T_SEC, A, "Shubhali xat bankdan kelganga o'xshaydi. Eng to'g'ri harakat qaysi?", "havolani bosmasdan, bankning rasmiy raqamiga o'zingiz qo'ng'iroq qilib aniqlash",
  ["havolaga o'tib, ma'lumotlarni tekshirish", "xatga javob yozib, kod yuborish", "xatni do'stlarga yuborib maslahat so'rash"], "Ma'lumotni faqat rasmiy, o'zingiz topgan kanal orqali tekshirish kerak.", M_FISH)
Y(S7, T_SEC, B, "Ijtimoiy muhandislik nima?", "odamlarning ishonchi va psixologiyasidan foydalanib, maxfiy ma'lumot olish usullari",
  ["ijtimoiy tarmoqlarni dasturlash", "tarmoq uskunalarini sozlash", "antivirus dasturlarini yangilash"],
  "Ijtimoiy muhandislik texnik zaiflikka emas, inson omiliga qaratilgan (fishing, vishing, o'zini boshqa odam qilib ko'rsatish).", M_FISH)
Y(S7, T_SEC, A, "Ikki bosqichli autentifikatsiya (parol + SMS yoki ilova kodi) nima uchun foydali?", "parol o'g'irlansa ham, hisobga kirish uchun ikkinchi omil kerak bo'ladi",
  ["parolni eslab qolish shart bo'lmaydi", "Internet tezligi oshadi", "viruslarni avtomatik o'chiradi"],
  "Ikkinchi omil (telefondagi kod) bo'lmasa, o'g'irlangan parolning o'zi yetmaydi.", M_FISH)

# ---------------- E-hukumat va bulut ----------------
BU = ['IaaS', 'PaaS', 'SaaS', 'DaaS']
Y(S7, T_SEC, B, "my.gov.uz portali nima?", "Yagona interaktiv davlat xizmatlari portali",
  ["Ta'lim vazirligining elektron jurnali", "davlat ijtimoiy tarmog'i", "onlayn do'kon"], "my.gov.uz orqali fuqarolar davlat xizmatlariga elektron ariza beradi.", M_EGOV)
Y(S7, T_SEC, B, "Elektron raqamli imzo (ERI) nima uchun ishlatiladi?", "elektron hujjatni imzolash va uning muallifi hamda o'zgartirilmaganini tasdiqlash uchun",
  ["hujjatni chop etish uchun", "faylni siqish uchun", "Internet tezligini oshirish uchun"], "ERI qog'ozdagi imzo va muhr o'rnini bosadi, hujjat yaxlitligini kafolatlaydi.", M_EGOV)
Y(S7, T_SEC, B, "OneID tizimi nima uchun xizmat qiladi?", "davlat elektron xizmatlariga bitta login orqali kirish (yagona identifikatsiya) uchun",
  ["bank kartasini to'ldirish uchun", "onlayn kurslarni sotish uchun", "sayt kontentini boshqarish uchun"], "OneID – yagona identifikatsiya tizimi: bitta hisob bilan ko'plab davlat xizmatlaridan foydalaniladi.", M_EGOV)
Y(S7, T_SEC, A, "Maktab Google Docs'da hujjatlarni brauzer orqali yaratadi, dasturni o'rnatmaydi. Bu bulut xizmatining qaysi modeli?", 'SaaS',
  [x for x in BU if x != 'SaaS'], "SaaS (Software as a Service) – tayyor dasturdan brauzer orqali foydalanish.", M_EGOV)
Y(S7, T_SEC, A, "Kompaniya bulut provayderidan virtual serverlar va disklarni ijaraga oldi, OT va dasturlarni o'zi o'rnatadi. Bu qaysi model?", 'IaaS',
  [x for x in BU if x != 'IaaS'], "IaaS (Infrastructure as a Service) – hisoblash infratuzilmasini (server, tarmoq, xotira) ijaraga olish.", M_EGOV)
Y(S7, T_SEC, A, "Dasturchilar o'z ilovasini tayyor muhitga (OT, ma'lumotlar bazasi, server sozlangan) yuklab ishga tushiradi. Bu qaysi model?", 'PaaS',
  [x for x in BU if x != 'PaaS'], "PaaS (Platform as a Service) – ilova ishlab chiqish va joylashtirish uchun tayyor platforma.", M_EGOV)
Y(S7, T_SEC, A, "Bulutli disk (Google Drive, OneDrive) ning asosiy afzalligi qaysi?", "fayllarga istalgan qurilmadan kirish va ularni yo'qotishdan himoya (zaxira)",
  ["Internetsiz ham har doim ishlashi", "fayllar hajmini o'z-o'zidan kichraytirishi", "viruslarni yaratishi"], "Bulut fayllarni serverda saqlaydi: ular istalgan joydan ochiladi va qurilma buzilsa ham saqlanadi.", M_EGOV)

# ---------------- Tarmoq uskunalari ----------------
NU = ['marshrutizator (router)', 'kommutator (switch)', 'konsentrator (hub)', 'modem']
def nu(q, r, e):
    Y(S6, T_NET, A, q, r, [x for x in NU if x != r], e, M_NET)
nu("Qaysi qurilma turli tarmoqlarni (masalan, uy tarmog'i va Internetni) ulaydi va paketlar uchun yo'l tanlaydi?", 'marshrutizator (router)',
   "Router IP-manzillar asosida paketni bir tarmoqdan boshqasiga yo'naltiradi.")
nu("Lokal tarmoqda kelgan ma'lumotni faqat qabul qiluvchi kompyuter ulangan portga yuboradigan qurilma qaysi?", 'kommutator (switch)',
   "Switch MAC-manzillar jadvalidan foydalanib, kadrni faqat kerakli portga uzatadi.")
nu("Kelgan signalni barcha portlarga birdek tarqatadigan, eskirgan qurilma qaysi?", 'konsentrator (hub)',
   "Hub manzilni tahlil qilmaydi – signalni hamma portga yuboradi, shuning uchun tarmoqda to'qnashuvlar ko'payadi.")
nu("Kompyuterning raqamli signalini telefon liniyasi uchun analog signalga va aksincha o'giradigan qurilma qaysi?", 'modem',
   "Modem – modulyator-demodulyator: raqamli ↔ analog o'zgartirish.")
Y(S6, T_NET, A, "Internetda ma'lumot kichik bo'laklarga bo'linib, har bir bo'lak turli yo'llar bilan borishi mumkin. Bu qanday kommutatsiya?", 'paketlar kommutatsiyasi',
  ['kanallar kommutatsiyasi', 'xabarlar kommutatsiyasi', 'qo\'lda kommutatsiya'],
  "Paketlar kommutatsiyasida ma'lumot paketlarga bo'linadi; ular qabul qiluvchida qayta yig'iladi.", M_NET)
Y(S6, T_NET, A, "An'anaviy telefon suhbati davomida ikki abonent o'rtasida butun suhbat vaqtiga alohida aloqa yo'li ajratiladi. Bu qanday kommutatsiya?", 'kanallar kommutatsiyasi',
  ['paketlar kommutatsiyasi', 'xabarlar kommutatsiyasi', 'marshrutlash'],
  "Kanallar kommutatsiyasida aloqa boshida doimiy kanal o'rnatiladi va suhbat tugaguncha saqlanadi.", M_NET)

# ---------------- Pedagogik mahorat: nutq, refleksiya, didaktika, texnologiyalar ----------------
NT = ['diksiya', 'intonatsiya', 'temp', 'pauza']
def nt(q, r, e):
    Y(S10, 'Nutq texnikasi va madaniyati', A, q, r, [x for x in NT if x != r], e, M_PED)
nt("O'qituvchi so'zlarni aniq va ravshan talaffuz qiladi, har bir tovush tushunarli eshitiladi. Nutq texnikasining qaysi elementi?", 'diksiya', "Diksiya – tovush va so'zlarni aniq talaffuz qilish.")
nt("O'qituvchi muhim qoidani aytishdan oldin biroz to'xtab, o'quvchilar diqqatini jamladi. Bu qaysi vosita?", 'pauza', "Pauza muhim fikrni ajratib ko'rsatadi va tinglovchiga o'ylash imkonini beradi.")
nt("O'qituvchi savol, hayrat yoki ta'kidni ovoz ohangini o'zgartirib ifodaladi. Bu nima?", 'intonatsiya', "Intonatsiya – ovoz ohangining o'zgarishi orqali fikrga ma'no va hissiyot berish.")
nt("O'qituvchi yangi, murakkab materialni sekinroq, takrorlashni esa tezroq gapiradi. U nutqning qaysi xususiyatini boshqarmoqda?", 'temp', "Temp – nutq tezligi; u materialning murakkabligiga moslashtiriladi.")
Y(S10, 'Refleksiya', A, "Dars oxirida o'quvchilar «Bugun nimani o'rgandim? Nima qiyin bo'ldi? Nimani yana bilmoqchiman?» savollariga javob berdi. Bu darsning qaysi bosqichi?", 'refleksiya',
  ['motivatsiya', 'yangi mavzu bayoni', 'uyga vazifa'], "Refleksiya – o'z faoliyati va o'zlashtirgan bilimini anglash, baholash.", M_PED)
Y(S10, 'Refleksiya', A, "O'qituvchi darsdan keyin uni videoga qarab tahlil qildi: qaysi joyda o'quvchilar zerikdi, nimani o'zgartirish kerak. Bu nima?", "pedagogik refleksiya (o'z faoliyatini tahlil qilish)",
  ['summativ baholash', 'diagnostik test', 'darsni rejalashtirish'], "O'qituvchining o'z ish uslubini tanqidiy tahlil qilishi – pedagogik refleksiya, kasbiy o'sish manbai.", M_PED)
DT = ["izchillik va tizimlilik", "ko'rgazmalilik", "tushunarlilik (o'quvchi kuchiga moslik)", "nazariyaning amaliyot bilan bog'liqligi"]
def dt(q, r, e):
    Y(S10, 'Didaktik tamoyillar', A, q, r, [x for x in DT if x != r], e, M_PED)
dt("O'qituvchi yangi mavzuni oldingi bilimlarga tayanib, oddiydan murakkabga qarab tushuntiradi. Qaysi didaktik tamoyil?", 'izchillik va tizimlilik', "Bilimlar mantiqiy ketma-ketlikda, bir-biriga bog'lanib beriladi.")
dt("Kompyuter qurilmalari mavzusida o'qituvchi haqiqiy tizim blokini ochib ko'rsatdi. Qaysi tamoyil?", "ko'rgazmalilik", "Ko'rgazmalilik – o'rganilayotgan obyektni bevosita idrok etishga imkon berish.")
dt("O'qituvchi 5-sinf uchun topshiriqlarni ularning yosh va bilim darajasiga mos qilib tanladi. Qaysi tamoyil?", "tushunarlilik (o'quvchi kuchiga moslik)", "Material o'quvchining yosh xususiyati va tayyorgarligiga mos bo'lishi kerak.")
dt("O'quvchilar Excel'ni o'rgangach, oilaviy byudjet jadvalini tuzishdi. Qaysi tamoyil amalga oshdi?", "nazariyaning amaliyot bilan bog'liqligi", "Nazariy bilim hayotiy masalada qo'llandi.")
TT = ["muammoli ta'lim", "loyihaviy ta'lim", "keys-stadi", "dasturlashtirilgan ta'lim"]
def tt(q, r, e):
    Y(S10, "Ta'lim texnologiyalari", A, q, r, [x for x in TT if x != r], e, M_PED)
tt("O'qituvchi «Nega bir xil fayl ikki xil hajmda saqlanadi?» degan savol bilan ziddiyatli vaziyat yaratdi, o'quvchilar javobni mustaqil izlashdi. Bu qaysi texnologiya?", "muammoli ta'lim",
   "Muammoli vaziyat yaratish va yechimni izlash – muammoli ta'lim.")
tt("O'quvchilar 3 hafta davomida maktab uchun veb-sayt yaratib, oxirida uni taqdim etishdi. Bu qaysi texnologiya?", "loyihaviy ta'lim", "Real mahsulot bilan yakunlanadigan uzoq muddatli ish – loyihaviy ta'lim.")
tt("O'quvchilarga real kompaniyada ma'lumotlar sizib chiqqani haqidagi holat berildi, ular sabab va yechimlarni muhokama qilishdi. Bu qaysi usul?", "keys-stadi", "Keys-stadi – real vaziyatni (keysni) tahlil qilish va qaror topish.")


def build():
    out = []
    for x in Q:
        r = random.Random(x['q'])
        base = dict(sec=x['sec'], top=x['top'], lvl=x['lvl'], q=x['q'], e=x['e'], m=x['m'])
        if x['t'] == 'Y1':
            w = [v for v in x['wrong'] if v != x['right']][:3]
            assert len(w) == 3 and len(set(w + [x['right']])) == 4, x['q']
            o = [x['right']] + w; r.shuffle(o)
            out.append(dict(base, t='Y1', o=o, a=o.index(x['right'])))
        elif x['t'] == 'Y2':
            L = [p[0] for p in x['pairs']]; R = [p[1] for p in x['pairs']]
            out.append(dict(base, t='Y2', L=L, R=R, a=list(range(len(L)))))
        else:
            L = x['order'][:]; r.shuffle(L)
            out.append(dict(base, t='Y3', L=L, a=[L.index(v) for v in x['order']]))
    return out


DROP = ['Masalani kompyuterda yechish bosqichlarini', "so'zlarni aniq va ravshan talaffuz", "«Bugun nimani o'rgandim? Nima qiyin",
        'oldingi bilimlarga tayanib, oddiydan murakkabga', '3 hafta davomida maktab uchun veb-sayt', 'Grafik formatlarni ularning xususiyati']


def items():
    return [x for x in build() if not any(k in x['q'] for k in DROP)]


if __name__ == '__main__':
    its = items(); import collections
    print(len(its), collections.Counter(i['top'] for i in its))
