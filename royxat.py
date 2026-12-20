import sqlite3

baza = sqlite3.connect("dokon.db")
cursor = baza.cursor()
cursor.execute("SELECT id, nomi, narx, soni FROM mahsulotlar ORDER BY narx ASC")
mahsulotlar = cursor.fetchall()

if mahsulotlar:
    print("\nID | Mahsulot | Narx | Soni")
    for mahsulot in mahsulotlar:
        print(f"{mahsulot[0]} | {mahsulot[1]} | {mahsulot[2]:,} so'm | {mahsulot[3]}")
else:
    print("Hozircha mahsulot yo'q.")

baza.close()
