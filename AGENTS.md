# 17-dokon — loyiha yo‘riqnomasi

## Maqsad
Python va SQLite yordamida kichik do‘kon ombori hamda uning veb-saytini yaratish.

## Ma’lumotlar bazasi
- Fayl: `dokon.db`
- Jadval: `mahsulotlar`
- Ustunlar: `id` (INTEGER PRIMARY KEY AUTOINCREMENT), `nomi` (TEXT), `narx` (INTEGER), `soni` (INTEGER).

## Ishlash tartibi
1. Avval `dokon.db` bazasi va `mahsulotlar` jadvali mavjudligini tekshir.
2. Kerak bo‘lsa jadvalni `CREATE TABLE IF NOT EXISTS` bilan yarat.
3. Mahsulotlarni qo‘shish, ko‘rish, qidirish, narxini o‘zgartirish va o‘chirishni SQL orqali bajar.
4. Natijalarni tushunarli o‘zbekcha xabarlar bilan ko‘rsat.

## Qoidalar
- Dastlabki alohida mashq fayllarida (`yarat.py`, `qosh.py`, `royxat.py`, `qidir.py`, `ozgartir.py`, `ochir.py`) funksiya yozma.
- Bu 6 ta mashq faylini va `vitrina.py` faylini o‘zing ishga tushirma.
- Hech qanday paket yoki kutubxona o‘rnatma. Faqat Python standart kutubxonalaridan foydalan.
- SQL so‘rovlarida parametrli qiymatlardan foydalan.
- `dokon.py` menyusida `while True` bo‘lsin; har bir amal alohida funksiyada yozilsin.
- Foydalanuvchi son o‘rniga harf kiritsa, `ValueError` ni ushlab, tushunarli xabar ber.
