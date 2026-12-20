# 17-dokon uchun promptlar

## Prompt 1 — SQLite jadvalini yaratish
`yarat.py` faylini yoz. Python sqlite3 standart kutubxonasidan foydalan. `dokon.db` bazasini och va `mahsulotlar` jadvali mavjud bo'lmasa `CREATE TABLE IF NOT EXISTS` bilan yarat. Jadval ustunlari: id, nomi, narx, soni. Funksiya ishlatma. Kodni ishga tushirma. Avval kodni ko'rsat.

## Prompt 2 — menyuli dastur
`dokon.py` faylini yoz. SQLite bazasi `dokon.db`, jadval `mahsulotlar` (id, nomi, narx, soni). Menyu `while True` bilan ishlasin: 1 qo'shish, 2 ro'yxat, 3 qidirish, 4 narxni o'zgartirish, 5 o'chirish, 0 chiqish. Har bir amal alohida funksiyada bo'lsin. Narx, son va ID kiritish joylarida `try/except ValueError` ishlat. Parametrli SQL so'rovlaridan foydalan. Hech qanday paket o'rnatma. Avval reja ko'rsat, tasdiqlashimni kut.
