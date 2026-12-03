"""Veritabanı tablolarını scripts/setup.sql'e göre baştan kurar.

- pgAdmin kullanıyorsan bu dosyaya gerek yok: scripts/setup.sql'i Query Tool'da aç
  ve tamamını çalıştır.
- Terminalden: python scripts/init_db.py
  Bağlantı bilgileri data/questions.py içindeki connect_db() fonksiyonundan gelir;
  şifreni orada güncellediysen burada da geçerlidir.

Tekrar çalıştırmak güvenlidir: tablolar her seferinde silinip baştan kurulur.
"""
import os
import sys

KOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.append(KOK)
from data.questions import connect_db  # noqa: E402

with open(os.path.join(KOK, 'scripts', 'setup.sql'), encoding='utf-8') as f:
    sql = f.read()

conn = connect_db()
cur = conn.cursor()
cur.execute(sql)
conn.commit()
cur.close()
conn.close()
print("Tablolar scripts/setup.sql'e göre baştan kuruldu.")
