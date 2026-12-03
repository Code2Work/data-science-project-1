"""Veritabanı tablolarını scripts/setup.sql'e göre baştan kurar.

- pgAdmin kullanıyorsan bu dosyaya gerek yok: scripts/setup.sql'i Query Tool'da aç
  ve tamamını çalıştır.
- Terminalden: python scripts/init_db.py
  Bağlantı bilgileri data/questions.py içindeki connect_db() fonksiyonundan gelir;
  şifreni orada güncellediysen burada da geçerlidir. Oradaki schema ayarını da kullanır.

Tekrar çalıştırmak güvenlidir: tablolar her seferinde silinip baştan kurulur.
"""
import os
import sys

KOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.append(KOK)
from data.questions import connect_db  # noqa: E402
import data.questions as ayarlar  # noqa: E402

with open(os.path.join(KOK, 'scripts', 'setup.sql'), encoding='utf-8') as f:
    sql = f.read()

schema = getattr(ayarlar, 'schema', 'public')

conn = connect_db()
cur = conn.cursor()
if schema != 'public':
    # README → "İpucu: Ayrı Schema Kullanmak"
    cur.execute(f'CREATE SCHEMA IF NOT EXISTS "{schema}"')
    cur.execute(f'SET search_path TO "{schema}"')
cur.execute(sql)
conn.commit()
cur.close()
conn.close()
print(f"Tablolar scripts/setup.sql'e göre baştan kuruldu ({schema} schema).")
