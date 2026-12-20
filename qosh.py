import sqlite3

nomi = input("Mahsulot nomi: ").strip()

try:
    narx = int(input("Narxi (so'm): "))
    soni = int(input("Soni: "))
    if not nomi or narx < 0 or soni < 0:
        print("Nomi bo'sh bo'lmasin, narx va soni manfiy bo'lmasin.")
    else:
        baza = sqlite3.connect("dokon.db")
        cursor = baza.cursor()
        cursor.execute(
            "INSERT INTO mahsulotlar (nomi, narx, soni) VALUES (?, ?, ?)",
            (nomi, narx, soni)
        )
        baza.commit()
        baza.close()
        print("Mahsulot bazaga qo'shildi.")
except ValueError:
    print("Narx va soni butun son bo'lishi kerak.")
