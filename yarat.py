import sqlite3

baza = sqlite3.connect("dokon.db")
cursor = baza.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS mahsulotlar (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nomi TEXT NOT NULL,
    narx INTEGER NOT NULL,
    soni INTEGER NOT NULL
)
""")

baza.commit()
baza.close()
print("Mahsulotlar jadvali tayyor.")
