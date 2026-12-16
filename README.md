# Informatika 86+

Informatika o'qituvchilarini attestatsiyaga (86+ ball) tayyorlovchi ilova.

- **web/** — ilovaning o'zi: diagnostika va shaxsiy reja, adaptiv mashq (Elo), takrorlash (FSRS), real formatdagi sinov (50 savol, 120 daqiqa), kod trenajyori, darslik qidiruvi, sozlamalar. Internetsiz ishlaydi.
- **android/** — Android ilova (WebView). `web/` papkasi APK ichiga joylanadi, shuning uchun ilova internetsiz ishlaydi va hech qanday saytga bog'liq emas.
- **.github/workflows/** — APK yig'ish va GitHub Releases'ga chiqarish; veb-versiyani Pages'ga joylash.

## Telefonga o'rnatish
1. Repo sahifasida **Releases** → eng yangi versiya → `Informatika86-v….apk` faylini yuklab oling.
2. Faylni oching. Telefon so'rasa, brauzer yoki fayl menejeriga «Noma'lum manbalardan o'rnatish»ga ruxsat bering.
3. Yangi versiya chiqqanda xuddi shunday o'rnating — eski ilovani **o'chirmang**. U ustidan yangilanadi va natijalar saqlanib qoladi.

> Agar telefoningizda v0.2.3 dan oldingi (TWA) versiya bo'lsa, uni bir marta o'chirib, yangisini o'rnating. Undan keyingi barcha versiyalar bir xil imzo bilan chiqadi va ustidan yangilanadi.

## Natijalar qanday saqlanadi
- Ilova ichida ikki joyda: WebView xotirasi va `files/state.json` (oldingi nusxasi `state.prev.json`). Biri yo'qolsa, ikkinchisidan tiklanadi.
- **Sozlamalar → Zaxira nusxa olish** — barcha natijalarni bitta JSON faylga saqlaydi (Telegram, Drive). Yangi telefonda **Zaxiradan tiklash** orqali qaytariladi.
- Android avtomatik zaxirasi (Google hisobi) ham yoqilgan.

## Sozlamalar
Mavzu, matn o'lchami, kunlik maqsad, imtihon sanasi, mashqdagi savollar soni, izohlar, generator savollari, sinov taymeri, tebranish, kunlik eslatma, zaxira/tiklash/tozalash va **Qat'iy rejim**.

### Qat'iy rejim
Yoqilsa, kunlik maqsad bajarilmaguncha ilova Android'ning «Ilovani mahkamlash» (screen pinning, lock task) rejimiga o'tadi: «Bosh ekran» va «Ilovalar» tugmalari ishlamaydi, «Orqaga» tugmasi ilovadan chiqarmaydi. Ekran odatdagidek o'chadi; yoqilganda yana shu ilova ochiladi. Maqsad bajarilishi bilan rejim avtomatik o'chadi va ertasi kuni yana yoqiladi. Rejim faol paytda uni o'chirib yoki maqsadni kamaytirib bo'lmaydi.

Cheklov: oddiy telefonda Android tizimi favqulodda chiqish yo'lini qoldiradi («Orqaga» va «Ilovalar» tugmalarini birga uzoq bosish). Uni to'liq yopib bo'lmaydi, lekin telefon sozlamalarida «Chiqishda PIN so'rash»ni yoqsangiz, chiqish uchun ekran qulfi kodi kerak bo'ladi.

## Imzo kalitlari
- `android/app/signing/sideload.jks` — Releases'dagi APK uchun doimiy kalit. U ataylab ochiq repoda turadi: har yig'ish bir xil imzoga ega bo'lishi va eski versiya ustidan o'rnatilishi uchun. Kamchiligi: kalit ochiq bo'lgani uchun boshqa birov ham shu imzo bilan APK yasashi mumkin — ilovani faqat shu repo Releases sahifasidan yuklang.
- Play Market uchun alohida maxfiy kalit ishlatiladi: repo **Secrets**'ga `KEYSTORE_BASE64`, `KEYSTORE_PASSWORD`, `KEY_ALIAS`, `KEY_PASSWORD` qo'shilsa, CI imzolangan AAB ham yig'adi.

## Veb-versiya (ixtiyoriy)
**Settings → Pages → Source: GitHub Actions** yoqilsa, `web/` o'zgarishida sayt `https://<foydalanuvchi>.github.io/<repo>/` manziliga joylanadi. Android ilova uchun bu shart emas.

## Savollar bazasi
1503 ta savol (9 bo'lim, Y1/Y2/Y3) + 24 ta generator shabloni. Hisob-kitob savollari va kod natijalari dasturiy tekshirilgan.

## Litsenziyalar
Shriftlar: IBM Plex Sans, JetBrains Mono — SIL Open Font License (`web/fonts/`).
