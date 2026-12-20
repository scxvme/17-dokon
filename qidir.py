import sqlite3

nomi = input("Qidiriladigan mahsulot nomi: ").strip()

baza = sqlite3.connect("dokon.db")
cursor = baza.cursor()
cursor.execute(
    "SELECT id, nomi, narx, soni FROM mahsulotlar WHERE LOWER(nomi) = LOWER(?)",
    (nomi,)
)
mahsulot = cursor.fetchone()

if mahsulot:
    print(f"ID: {mahsulot[0]}")
    print(f"Nomi: {mahsulot[1]}")
    print(f"Narxi: {mahsulot[2]:,} so'm")
    print(f"Soni: {mahsulot[3]}")
else:
    print("Bunday mahsulot yo'q.")

baza.close()
