import sqlite3

DB = "dokon.db"

def ulanish():
    return sqlite3.connect(DB)

def qoshish():
    nomi = input("Mahsulot nomi: ").strip()
    try:
        narx = int(input("Narxi (so'm): "))
        soni = int(input("Soni: "))
        if not nomi or narx < 0 or soni < 0:
            print("Nomi bo'sh bo'lmasin, narx va soni manfiy bo'lmasin.")
            return
        with ulanish() as baza:
            baza.execute(
                "INSERT INTO mahsulotlar (nomi, narx, soni) VALUES (?, ?, ?)",
                (nomi, narx, soni)
            )
        print("Mahsulot qo'shildi.")
    except ValueError:
        print("Xato: narx va soni raqam bo'lishi kerak.")

def royxat():
    with ulanish() as baza:
        mahsulotlar = baza.execute(
            "SELECT id, nomi, narx, soni FROM mahsulotlar ORDER BY narx ASC"
        ).fetchall()
    if not mahsulotlar:
        print("Mahsulotlar mavjud emas.")
        return
    print("\nID | Nomi | Narxi | Soni")
    for p in mahsulotlar:
        print(f"{p[0]} | {p[1]} | {p[2]:,} so'm | {p[3]}")

def qidirish():
    nomi = input("Mahsulot nomi: ").strip()
    with ulanish() as baza:
        p = baza.execute(
            "SELECT id, nomi, narx, soni FROM mahsulotlar WHERE LOWER(nomi)=LOWER(?)",
            (nomi,)
        ).fetchone()
    if p:
        print(f"ID: {p[0]} | {p[1]} | {p[2]:,} so'm | Soni: {p[3]}")
    else:
        print("Bunday mahsulot yo'q.")

def narx_ozgartirish():
    try:
        mahsulot_id = int(input("Mahsulot ID: "))
        yangi_narx = int(input("Yangi narx: "))
        if yangi_narx < 0:
            print("Narx manfiy bo'lmasligi kerak.")
            return
        with ulanish() as baza:
            cursor = baza.execute(
                "UPDATE mahsulotlar SET narx=? WHERE id=?",
                (yangi_narx, mahsulot_id)
            )
        print("Narx o'zgartirildi." if cursor.rowcount else "Bunday ID topilmadi.")
    except ValueError:
        print("Xato: ID va narx raqam bo'lishi kerak.")

def ochirish():
    try:
        mahsulot_id = int(input("O'chiriladigan mahsulot ID: "))
        with ulanish() as baza:
            cursor = baza.execute("DELETE FROM mahsulotlar WHERE id=?", (mahsulot_id,))
        print(f"O'chirilgan qatorlar soni: {cursor.rowcount}")
    except ValueError:
        print("Xato: ID raqam bo'lishi kerak.")

def main():
    with ulanish() as baza:
        baza.execute("""
        CREATE TABLE IF NOT EXISTS mahsulotlar (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nomi TEXT NOT NULL,
            narx INTEGER NOT NULL,
            soni INTEGER NOT NULL
        )
        """)
    while True:
        print("\n===== 17-DOKON =====")
        print("1 — Mahsulot qo'shish")
        print("2 — Mahsulotlar ro'yxati")
        print("3 — Mahsulot qidirish")
        print("4 — Narxni o'zgartirish")
        print("5 — Mahsulotni o'chirish")
        print("0 — Chiqish")
        tanlov = input("Tanlang: ").strip()
        if tanlov == "1":
            qoshish()
        elif tanlov == "2":
            royxat()
        elif tanlov == "3":
            qidirish()
        elif tanlov == "4":
            narx_ozgartirish()
        elif tanlov == "5":
            ochirish()
        elif tanlov == "0":
            print("Dastur yakunlandi.")
            break
        else:
            print("Noto'g'ri tanlov. 0 dan 5 gacha tanlang.")

if __name__ == "__main__":
    main()
