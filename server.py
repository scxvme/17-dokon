import sqlite3
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs
from html import escape

DB = "dokon.db"

def baza_och():
    return sqlite3.connect(DB)

class DokonHandler(BaseHTTPRequestHandler):
    def javob(self, matn, status=200):
        data = matn.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        with baza_och() as db:
            mahsulotlar = db.execute(
                "SELECT id, nomi, narx, soni FROM mahsulotlar ORDER BY id DESC"
            ).fetchall()

        cards = ""
        for p in mahsulotlar:
            holat = '<span class="out">Tugadi</span>' if p[3] == 0 else f'<span class="stock">Soni: {p[3]}</span>'
            cards += f"""
            <article class="card">
              <small>ID: {p[0]}</small><h3>{escape(p[1])}</h3>
              <strong>{p[2]:,} so'm</strong><p>{holat}</p>
              <form method="POST">
                <input type="hidden" name="action" value="update">
                <input type="hidden" name="id" value="{p[0]}">
                <input name="narx" type="number" min="0" placeholder="Yangi narx" required>
                <button> narxni saqlash </button>
              </form>
              <form method="POST" onsubmit="return confirm('Mahsulot o‘chirilsinmi?')">
                <input type="hidden" name="action" value="delete">
                <input type="hidden" name="id" value="{p[0]}">
                <button class="delete">O'chirish</button>
              </form>
            </article>"""

        page = f"""<!doctype html><html lang="uz"><head><meta charset="utf-8">
        <meta name="viewport" content="width=device-width,initial-scale=1">
        <title>17-Dokon</title><style>
        *{{box-sizing:border-box}}body{{margin:0;background:#f3f6fb;color:#172033;font-family:Arial}}
        header{{background:linear-gradient(120deg,#172554,#2563eb);color:white;padding:35px;text-align:center}}
        main{{max-width:1100px;margin:30px auto;padding:0 18px}}
        .add,.card{{background:white;padding:22px;border-radius:16px;box-shadow:0 8px 24px #17203312}}
        .add{{margin-bottom:22px}}input{{padding:11px;border:1px solid #ccd4e0;border-radius:8px;margin:5px;max-width:100%}}
        button{{padding:10px 14px;border:0;border-radius:8px;background:#2563eb;color:white;cursor:pointer;margin:5px}}
        .delete{{background:#dc2626}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:17px}}
        .card h3{{font-size:21px}}.card strong{{font-size:24px;color:#2563eb}}small{{color:#778399}}
        .out{{color:#dc2626;font-weight:bold}}.stock{{color:#15803d;font-weight:bold}}
        </style></head><body><header><h1>17-DOKON</h1><p>Do'kon boshqaruv paneli</p></header>
        <main><section class="add"><h2>Yangi mahsulot qo'shish</h2>
        <form method="POST"><input type="hidden" name="action" value="add">
        <input name="nomi" placeholder="Mahsulot nomi" required>
        <input name="narx" type="number" min="0" placeholder="Narxi" required>
        <input name="soni" type="number" min="0" placeholder="Soni" required>
        <button>Mahsulot qo'shish</button></form></section>
        <h2>Mahsulotlar</h2><div class="grid">{cards or '<p>Mahsulotlar hozircha yo‘q.</p>'}</div>
        </main></body></html>"""
        self.javob(page)

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        form = parse_qs(self.rfile.read(length).decode("utf-8"))
        action = form.get("action", [""])[0]
        try:
            with baza_och() as db:
                if action == "add":
                    nomi = form.get("nomi", [""])[0].strip()
                    narx = int(form.get("narx", [""])[0])
                    soni = int(form.get("soni", [""])[0])
                    if not nomi or narx < 0 or soni < 0:
                        raise ValueError
                    db.execute("INSERT INTO mahsulotlar(nomi,narx,soni) VALUES(?,?,?)", (nomi,narx,soni))
                elif action == "update":
                    narx = int(form.get("narx", [""])[0])
                    mahsulot_id = int(form.get("id", [""])[0])
                    if narx < 0:
                        raise ValueError
                    db.execute("UPDATE mahsulotlar SET narx=? WHERE id=?", (narx,mahsulot_id))
                elif action == "delete":
                    mahsulot_id = int(form.get("id", [""])[0])
                    db.execute("DELETE FROM mahsulotlar WHERE id=?", (mahsulot_id,))
        except (ValueError, IndexError):
            self.javob("<h2>Ma'lumot noto'g'ri kiritildi.</h2><a href='/'>Orqaga</a>", 400)
            return
        self.send_response(303)
        self.send_header("Location", "/")
        self.end_headers()

if __name__ == "__main__":
    with baza_och() as db:
        db.execute("""CREATE TABLE IF NOT EXISTS mahsulotlar (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nomi TEXT NOT NULL, narx INTEGER NOT NULL, soni INTEGER NOT NULL
        )""")
    print("Sayt ochildi: http://localhost:8000  (to'xtatish: Ctrl+C)")
    HTTPServer(("localhost", 8000), DokonHandler).serve_forever()
