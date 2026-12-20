import sqlite3

try:
    mahsulot_id = int(input("O'chiriladigan mahsulot ID raqami: "))
    baza = sqlite3.connect("dokon.db")
    cursor = baza.cursor()
    cursor.execute("DELETE FROM mahsulotlar WHERE id = ?", (mahsulot_id,))
    baza.commit()
    print(f"O'chirilgan qatorlar soni: {cursor.rowcount}")
    baza.close()
except ValueError:
    print("ID butun son bo'lishi kerak.")
