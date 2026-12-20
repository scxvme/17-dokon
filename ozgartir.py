import sqlite3

try:
    mahsulot_id = int(input("Mahsulot ID raqami: "))
    yangi_narx = int(input("Yangi narx (so'm): "))
    if yangi_narx < 0:
        print("Narx manfiy bo'lishi mumkin emas.")
    else:
        baza = sqlite3.connect("dokon.db")
        cursor = baza.cursor()
        cursor.execute(
            "UPDATE mahsulotlar SET narx = ? WHERE id = ?",
            (yangi_narx, mahsulot_id)
        )
        baza.commit()
        if cursor.rowcount > 0:
            print("Mahsulot narxi o'zgartirildi.")
        else:
            print("Bunday ID topilmadi.")
        baza.close()
except ValueError:
    print("ID va narx butun son bo'lishi kerak.")
