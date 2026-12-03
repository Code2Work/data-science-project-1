import datetime
from decimal import Decimal
import sys
import os
import requests
from unittest.mock import MagicMock, patch
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import pytest
from data.questions import question_10_query, question_1_query, question_2_query, question_3_query, question_4_query, question_5_query, question_6_query, question_7_query, question_8_query, question_9_query

# ─────────────────────────────────────────────
# Kaizu ID'n — Profile → Settings → User ID
# Skorunun Kaizu'ya gitmesi için 0 yerine kendi ID'ni yaz.
# ─────────────────────────────────────────────
USER_ID = 0  # ← BURAYI DEĞİŞTİR


# ─────────────────────────────────────────────
# Kurulum kontrolü (skoru etkilemez, sadece uyarır):
# setup.sql yarım ya da birden fazla kez çalıştırılırsa tablolardaki satır
# sayısı değişir ve testler anlamsız hatalar verir.
# ─────────────────────────────────────────────
BEKLENEN_SATIR = {"customers": 7, "products": 6, "orders": 7}


def veri_kontrolu():
    from data.questions import connect_db
    try:
        conn = connect_db()
        cur = conn.cursor()
        cur.execute(
            """SELECT table_schema FROM information_schema.tables
               WHERE table_type = 'BASE TABLE' AND table_name = ANY(%s)
               GROUP BY table_schema HAVING COUNT(DISTINCT table_name) = %s""",
            (list(BEKLENEN_SATIR), len(BEKLENEN_SATIR)),
        )
        semalar = [r[0] for r in cur.fetchall()]
        durum = {}
        for sema in semalar:
            sayilar = {}
            for tablo in BEKLENEN_SATIR:
                cur.execute(f'SELECT COUNT(*) FROM "{sema}"."{tablo}"')
                sayilar[tablo] = cur.fetchone()[0]
            if sayilar == BEKLENEN_SATIR:
                conn.close()
                return None
            durum[sema] = sayilar
        conn.close()
    except Exception as e:
        return f"\n⚠️  Veritabanına bağlanılamadı: {e}\n   data/questions.py içindeki connect_db() bilgilerini (şifreni) kontrol et."
    if not durum:
        return "\n⚠️  Proje tabloları veritabanında bulunamadı. Önce scripts/setup.sql dosyasının tamamını çalıştır."
    satirlar = ["", "⚠️  Tablolardaki satır sayısı beklenenden farklı:"]
    for sema, sayilar in durum.items():
        farklar = [f"{t} {s} (olması gereken {BEKLENEN_SATIR[t]})" for t, s in sayilar.items() if s != BEKLENEN_SATIR[t]]
        satirlar.append(f"   [{sema}] " + ", ".join(farklar))
    satirlar.append("   Kurulum birden fazla kez ya da yarım çalıştırılmış olabilir.")
    satirlar.append("   scripts/setup.sql dosyasının TAMAMINI yeniden çalıştır (tabloları silip baştan kurar), sonra testleri tekrar çalıştır.")
    return "\n".join(satirlar)


def run_common_test(expected_data, tested_func):
    result = tested_func()
    assert result == expected_data

def test_question_1_query():
    # Soru sıralama istemiyor: sıradan bağımsız, satır satır karşılaştır
    expected_data = [
        ('Ali Veli', 'Turkey'),
        ('Ayşe Yılmaz', 'Turkey'),
        ('John Doe', 'USA'),
        ('Emma Brown', 'UK'),
        ('Carlos Mendez', 'Mexico'),
        ('Merve Demir', 'Turkey'),
        ('Can Öztürk', 'Turkey')
    ]
    result = question_1_query()
    assert sorted(result) == sorted(expected_data)
    

def test_question_2_query():
    expected = [
        (6, 5, datetime.date(2023, 6, 18), Decimal('1899.00')),
        (3, 3, datetime.date(2023, 1, 5), Decimal('1250.75')),
        (2, 2, datetime.date(2022, 6, 10), Decimal('499.99')),
        (5, 4, datetime.date(2023, 7, 2), Decimal('329.50')),
        (1, 1, datetime.date(2022, 1, 15), Decimal('249.90'))
    ]
    run_common_test(expected, question_2_query)
   

def test_question_3_query():
    expected = [('USB-C Cable', Decimal('49.95')), ('Wireless Mouse', Decimal('199.90')), ('Laptop Stand', Decimal('329.50'))]
    run_common_test(expected, question_3_query)


def test_question_4_query():
    expected = [(3, 'John Doe', 'john.doe@example.com', 'USA', datetime.date(2020, 11, 15)), (2, 'Ayşe Yılmaz', 'ayse.yilmaz@example.com', 'Turkey', datetime.date(2021, 5, 3)), (6, 'Merve Demir', 'merve.d@example.com', 'Turkey', datetime.date(2021, 9, 30)), (1, 'Ali Veli', 'ali.veli@example.com', 'Turkey', datetime.date(2022, 1, 10)), (7, 'Can Öztürk', 'ozturk.can@example.com', 'Turkey', datetime.date(2022, 3, 25)), (5, 'Carlos Mendez', 'carlos.m@example.com', 'Mexico', datetime.date(2022, 7, 12)), (4, 'Emma Brown', 'emma.b@example.co.uk', 'UK', datetime.date(2023, 2, 21))]
    run_common_test(expected, question_4_query)
    

def test_question_5_query():
    expected = [('Gaming Keyboard', 150)]
    run_common_test(expected, question_5_query)


def test_question_6_query():
    expected = [(5, 4, datetime.date(2023, 7, 2), Decimal('329.50'))]
    run_common_test(expected, question_6_query)


def test_question_7_query():
    expected = [('27" Monitor',), ('Gaming Keyboard',), ('Laptop Stand',), ('Noise-Cancelling Headphones',), ('USB-C Cable',), ('Wireless Mouse',)]
    run_common_test(expected, question_7_query)
    

def test_question_8_query():
    expected = [(1, 'ali.veli@example.com'), (2, 'ayse.yilmaz@example.com'), (3, 'john.doe@example.com'), (4, 'emma.b@example.co.uk'), (5, 'carlos.m@example.com')]
    run_common_test(expected, question_8_query)

def test_question_9_query():
    expected = [(7, Decimal('49.95')), (4, Decimal('199.90')), (1, Decimal('249.90'))]
    run_common_test(expected, question_9_query)


def test_question_10_query():
    expected = [(1, 'Ali Veli', 'ali.veli@example.com', 'Turkey', datetime.date(2022, 1, 10)), (2, 'Ayşe Yılmaz', 'ayse.yilmaz@example.com', 'Turkey', datetime.date(2021, 5, 3)), (7, 'Can Öztürk', 'ozturk.can@example.com', 'Turkey', datetime.date(2022, 3, 25)), (6, 'Merve Demir', 'merve.d@example.com', 'Turkey', datetime.date(2021, 9, 30))]
    run_common_test(expected, question_10_query)


def send_post_request(url: str, data: dict, headers: dict = None):
    try:
        response = requests.post(url, json=data, headers=headers)
        response.raise_for_status()  # hata varsa exception fırlatır
        return response.json()
    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err} - Status Code: {response.status_code}")
    except Exception as err:
        print(f"Other error occurred: {err}")


class ResultCollector:
    def __init__(self):
        self.passed = 0
        self.failed = 0

    def pytest_runtest_logreport(self, report):
        if report.when == "call":
            if report.passed:
                self.passed += 1
            elif report.failed:
                self.failed += 1

def run_tests():
    collector = ResultCollector()
    pytest.main(["tests"], plugins=[collector])
    uyari = veri_kontrolu()
    if uyari:
        print(uyari)
    total = collector.passed + collector.failed
    print(f"\nToplam Basarili: {collector.passed}")
    print(f"Toplam Basarisiz: {collector.failed}")

    if total == 0:
        print("Hic test calistirilmadi.")
        return

    user_score = round((collector.passed / total) * 100, 2)
    print(f"Skor: {user_score}")

    if USER_ID == 0:
        print("\n⚠️  USER_ID=0 — tests/test_question.py dosyasının başına kendi Kaizu ID'ni yazmadın, skor gönderilmeyecek.")
        return

    url = "https://kaizu-api-8cd10af40cb3.herokuapp.com/projectLog"
    payload = {
        "user_id": USER_ID,
        "project_id": 34,
        "user_score": user_score,
        "is_auto": True
    }
    headers = {"Content-Type": "application/json"}
    send_post_request(url, payload, headers)

if __name__ == "__main__":
    run_tests()
