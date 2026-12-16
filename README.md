# Informatika 86+

Informatika o'qituvchilarini attestatsiyaga (86+ ball) tayyorlovchi ilova.

- **web/** — ilovaning o'zi (PWA): diagnostika va shaxsiy reja, adaptiv mashq (Elo), takrorlash (FSRS), real formatdagi sinov (50 savol, 120 daqiqa), kod trenajyori, darslik qidiruvi. Internetsiz ishlaydi.
- **android/** — Android o'rami (Trusted Web Activity): GitHub Pages'dagi veb-ilovani Play Market'ga mos ilova sifatida ochadi.
- **.github/workflows/** — avtomatik joylash (Pages) va APK/AAB yig'ish.

## Savollar bazasi
1503 ta savol (9 bo'lim, Y1/Y2/Y3) + 24 ta generator shabloni. Hisob-kitob savollari va kod natijalari dasturiy tekshirilgan.

## Ishga tushirish
1. **Settings → Pages → Source: GitHub Actions** ni yoqing. Har `web/` o'zgarishida sayt yangilanadi: `https://<foydalanuvchi>.github.io/<repo>/`.
2. **Actions → «Android ilovani yig'ish»** — har yig'ishda debug APK artefakt sifatida yuklanadi (telefonga o'rnatib sinash uchun).
3. Play Market uchun imzolangan AAB: repo **Secrets**'ga `KEYSTORE_BASE64`, `KEYSTORE_PASSWORD`, `KEY_ALIAS`, `KEY_PASSWORD` qo'shing va `v0.1.0` kabi teg qo'ying.

## Manzil satrini yashirish (Digital Asset Links)
TWA manzil satrisiz ochilishi uchun domen ildizida `/.well-known/assetlinks.json` bo'lishi kerak. Loyiha sahifasi (`github.io/<repo>/`) buni bera olmaydi — o'z domeningiz (masalan, `informatika86.uz`) yoki `<foydalanuvchi>.github.io` repozitoriysi kerak. Unga qadar ilova ishlaydi, faqat tepada ingichka manzil satri ko'rinadi.

## Litsenziyalar
Shriftlar: IBM Plex Sans, JetBrains Mono — SIL Open Font License (`web/fonts/`).
