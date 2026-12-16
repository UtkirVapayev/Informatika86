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
Mavzu, matn o'lchami, kunlik XP maqsadi (30/50/100/200), imtihon sanasi, mashqdagi savollar soni, izohlar, generator savollari, sinov taymeri, tebranish, kunlik eslatma, zaxira/tiklash/tozalash va### XP
XP faqat to'g'ri javob uchun beriladi: 2 XP, darajangizdan qiyin savol — 3 XP. Xato javob va bugun allaqachon to'g'ri yechilgan savolni qayta yechish XP bermaydi.

### Qat'iy rejim
- **Qulf vaqtlari (har kuni):** shu vaqtlarda ilova o'zi ochiladi va ekranga mahkamlanadi (Android lock task).
- **Qulf qachon ochiladi:** kunlik XP maqsadi bajarilganda yoki qulfdan keyin +20/+30/+50 XP to'planganda.
- **Maksimal qulf vaqti:** 30/60/90/120 daqiqa yoki cheksiz.
- **Yaqinda mashq qilgan bo'lsa, o'tkazib yuborish:** yo'q/30/60/120 daqiqa.
- **Favqulodda:** 112 ga qo'ng'iroq tugmasi va «Favqulodda ochish» (3 soniya bosib turish + tasdiq, soni hisoblanadi).
- Ekran odatdagidek o'chadi. Ilovadan chiqib ketilsa, «Boshqa ilovalar ustidan ko'rsatish» ruxsati bo'lsa ilova qaytariladi.
- Kerakli ruxsatlar: «Boshqa ilovalar ustidan ko'rsatish», «Signal va eslatmalar» (Android 12+), bildirishnomalar, «Ilovani mahkamlash».

Cheklov: oddiy telefonda Android tizimi favqulodda chiqish yo'lini qoldiradi («Orqaga» va «Ilovalar» tugmalarini birga uzoq bosish). «Chiqishda PIN so'rash»ni yoqish tavsiya etiladi.

odi kerak bo'ladi.

## Premium litsenziya
- Bepul: diagnostika va reja, kuniga 25 ta savol (mashq, takrorlash, hisob-kitob), 1 ta to'liq sinov, kod trenajyori, darslik qidiruvi. Qat'iy rejim — Premium.
- Narxlar, bepul chegaralar va sotuvchi kontakti `web/shop.json` faylida (kodni o'zgartirmasdan tahrirlanadi).
- Premium kodi Ed25519 bilan imzolanadi va telefonning **Ilova ID**'siga bog'lanadi (Sozlamalar → Tarif → Premium). Ilova kodni internetsiz tekshiradi.
- Kod yaratish: `tools/license/kod-generator.html` (brauzerda, internetsiz) yoki `tools/license/gen_code.py`. Ikkalasiga ham **yopiq kalit** kerak — u repoda yo'q va bo'lmasligi kerak.

## Imzo kalitlari
- `android/app/signing/sideload.jks` — Releases'dagi APK uchun doimiy kalit. U ataylab ochiq repoda turadi: har yig'ish bir xil imzoga ega bo'lishi va eski versiya ustidan o'rnatilishi uchun. Kamchiligi: kalit ochiq bo'lgani uchun boshqa birov ham shu imzo bilan APK yasashi mumkin — ilovani faqat shu repo Releases sahifasidan yuklang.
- Play Market uchun alohida maxfiy kalit ishlatiladi: repo **Secrets**'ga `KEYSTORE_BASE64`, `KEYSTORE_PASSWORD`, `KEY_ALIAS`, `KEY_PASSWORD` qo'shilsa, CI imzolangan AAB ham yig'adi.

## Veb-versiya (ixtiyoriy)
**Settings → Pages → Source: GitHub Actions** yoqilsa, `web/` o'zgarishida sayt `https://<foydalanuvchi>.github.io/<repo>/` manziliga joylanadi. Android ilova uchun bu shart emas.

## Savollar bazasi
Faol savollar: 1503 ta (9 bo'lim, Y1/Y2/Y3) + 24 ta generator shabloni. Hisob-kitob savollari va kod natijalari dasturiy tekshirilgan.

Mualliflik huquqi: eski to'plamlardan (313) va real imtihondan (34) olingan savollar `hide: true` bilan yashirilgan va ilovada ko'rsatilmaydi. Ularning o'rniga 347 ta qayta yozilgan original savol qo'shilgan (`src: "Qayta yozilgan (Claude)"`, `rw` — almashtirilgan savol id'si, eski savolda `by` — yangi savol id'si). Id'lar o'zgarmaydi, foydalanuvchi natijalari saqlanadi. Qayta yozilgan savollar inson ekspert tekshiruvidan o'tishi kerak.

## Litsenziyalar
Shriftlar: IBM Plex Sans, JetBrains Mono — SIL Open Font License (`web/fonts/`).
