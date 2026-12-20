import sqlite3
from html import escape
from pathlib import Path

with sqlite3.connect("dokon.db") as baza:
    mahsulotlar = baza.execute(
        "SELECT id, nomi, narx, soni FROM mahsulotlar ORDER BY nomi"
    ).fetchall()

kartochkalar = ""
for p in mahsulotlar:
    holat = '<span class="tugadi">Tugadi</span>' if p[3] == 0 else f'<span class="mavjud">Mavjud: {p[3]} ta</span>'
    kartochkalar += f"""
    <article class="card">
      <div class="id">#{p[0]}</div>
      <h2>{escape(p[1])}</h2>
      <div class="narx">{p[2]:,} so'm</div>
      {holat}
    </article>
    """

if not kartochkalar:
    kartochkalar = "<p>Hozircha mahsulotlar mavjud emas.</p>"

html = f"""<!DOCTYPE html>
<html lang="uz">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>17-Dokon | Vitrina</title>
<style>
* {{ box-sizing: border-box; }}
body {{ margin:0; font-family:Arial,sans-serif; background:#f2f5f9; color:#172033; }}
header {{ padding:42px 20px; text-align:center; color:white; background:linear-gradient(120deg,#172554,#2563eb); }}
header h1 {{ margin:0 0 8px; font-size:36px; }}
main {{ max-width:1050px; margin:35px auto; padding:0 18px; }}
.grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(220px,1fr)); gap:18px; }}
.card {{ background:white; border-radius:18px; padding:22px; box-shadow:0 8px 24px #17203312; }}
.card h2 {{ margin:14px 0; }}
.id {{ color:#8490a5; font-size:13px; }}
.narx {{ color:#2563eb; font-weight:800; font-size:25px; margin:18px 0; }}
.mavjud {{ color:#15803d; font-weight:700; }}
.tugadi {{ color:#dc2626; background:#fee2e2; padding:7px 12px; border-radius:20px; font-weight:700; }}
footer {{ text-align:center; color:#718096; padding:25px; }}
</style>
</head>
<body>
<header><h1>17-DOKON</h1><p>Mahsulotlarimiz bilan tanishing</p></header>
<main><div class="grid">{kartochkalar}</div></main>
<footer>17-Dokon • Mahsulotlar vitrinası</footer>
</body></html>"""

Path("vitrina.html").write_text(html, encoding="utf-8")
print(f"Vitrina tayyor: {len(mahsulotlar)} ta mahsulot.")
