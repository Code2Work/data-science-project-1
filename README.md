# Data Science SQL Project 1 - THE BASICS

## Proje Kurulumu

1. Projeyi **fork** edin ve kendi hesabınıza **clone** edin.
2. Terminal'de proje klasörüne girin.

### Mac / Linux
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Windows
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Veritabanı Kurulumu

Soruları çözebilmek için önce local PostgreSQL veritabanınızda tabloları oluşturmanız gerekiyor:

Tablolar ve veriler `scripts/setup.sql` dosyasında.

1. PostgreSQL'in bilgisayarınızda kurulu ve çalışır durumda olduğundan emin olun.
2. Tabloları kurun (iki yoldan biri):
   - **pgAdmin ile:** Sol menüde **`postgres`** veritabanına sağ tıklayıp **Query Tool**'u açın (testler bu veritabanına bağlanır). `scripts/setup.sql` dosyasını burada açın ve **tamamını tek seferde** çalıştırın (F5). Komutları tek tek seçip çalıştırmayın.
   - **Terminalden:** `data/questions.py` içindeki şifreyi kendi şifrenizle değiştirin, sonra `python scripts/init_db.py` çalıştırın.
3. Tabloların doğru oluştuğundan emin olmak için her tabloya birer `SELECT *` sorgusu atın.

> **Not:** `data/questions.py` içindeki `connect_db()` fonksiyonunda veritabanı bağlantı bilgileri var.
> Localinizde test ederken kendi bilgilerinizle değiştirin.
> **Pushlarken bu bilgileri varsayılan haliyle bırakın** (CI/CD ortamında bu bilgilerle çalışıyor).

> **Not:** `setup.sql` her çalıştığında tabloları silip baştan kurar; tekrar çalıştırmak güvenlidir. Testler beklenmedik şekilde kalıyorsa, aynı satırlar iki kez görünüyorsa ya da başka projenin tabloları karıştıysa `setup.sql`'in **tamamını** yeniden çalıştırman yeterli. Testi çalıştırdığında tablolardaki satır sayısı yanlışsa çıktı da seni uyarır.

## Başlangıç Ayarları

Kodlamaya başlamadan önce şu iki dosyada kendi bilgilerinizi güncellemeniz gerekiyor:

1. **`tests/test_question.py`** — Dosyanın başındaki `USER_ID = 0` satırına **kendi Kaizu ID'ni** yaz (Profile → Settings → User ID). Yazmazsan skorun gönderilmez.
2. **`data/questions.py`** — `connect_db()` fonksiyonundaki veritabanı şifresini kendi local PostgreSQL şifrenizle değiştirin. **Pushlarken varsayılan haliyle bırakın.**

## Çalışma Şekli

- Sadece `data/questions.py` dosyasında çalışın.
- Her `question_X_query()` fonksiyonu içindeki boş `cursor.execute('')` satırına SQL sorgunuzu yazın.
- Diğer dosyaları değiştirmeyin (`tests/test_question.py` içindeki `USER_ID` satırı hariç).

## Testleri Çalıştırma

```bash
python watch.py
```

Bu komut dosya değişikliklerini izler ve her kaydettiğinizde testleri otomatik çalıştırır. **Skorunu Kaizu'ya da gönderir.**

Tek seferlik çalıştırmak için:
```bash
python tests/test_question.py
```

> ⚠️ **Skorun Kaizu'ya gitmesi için** testleri yukarıdaki iki komuttan biriyle çalıştır.
> `pytest` komutu ya da VS Code'un test butonu sadece testleri çalıştırır, **skoru göndermez.**
> Göndermeden önce `tests/test_question.py` dosyasının başındaki `USER_ID`'nin kendi ID'n olduğundan emin ol.

## Tablolar

### customers
| Sütun | Tip |
|-------|-----|
| customer_id | SERIAL (PK) |
| customer_name | VARCHAR(100) |
| email | VARCHAR(100) |
| country | VARCHAR(50) |
| signup_date | DATE |

### products
| Sütun | Tip |
|-------|-----|
| product_id | SERIAL (PK) |
| product_name | VARCHAR(100) |
| price | NUMERIC(8,2) |
| stock_quantity | INTEGER |

### orders
| Sütun | Tip |
|-------|-----|
| order_id | SERIAL (PK) |
| customer_id | INTEGER (FK -> customers) |
| order_date | DATE |
| total_amount | NUMERIC(10,2) |

## Sorular

1. **customers** tablosundan tüm müşterilerin **adlarını ve ülkelerini** getir.

2. **orders** tablosundaki en yüksek tutarlı **5 siparişi**, tüm sütunlarıyla birlikte listele. (`total_amount`'a göre azalan sırada)

3. **products** tablosundan fiyatı en düşük **3 ürünü**, sadece **adları ve fiyatları** ile getir. (`price`'a göre artan sırada)

4. **customers** tablosundaki tüm müşterileri `signup_date`'e göre **eskiden yeniye** sırala. (Tüm sütunlar)

5. **products** tablosunda en fazla stoğa sahip ürünü, sadece **adı ve stock_quantity** ile getir. (1 kayıt)

6. **orders** tablosundaki **son siparişi** (tarihi en güncel olan) tüm sütunlarıyla listele. (1 kayıt)

7. **products** tablosundan sadece `product_name` sütununu **alfabetik sırada** getir.

8. **customers** tablosundan `customer_id`'ye göre sıralanmış ilk **5 müşteriyi**, sadece `customer_id` ve `email` sütunlarıyla getir.

9. **orders** tablosundaki tutarı en düşük **3 siparişi**, sadece `order_id` ve `total_amount` ile getir. (`total_amount`'a göre artan sırada)

10. **customers** tablosundan sadece **Türkiye'deki** (`country = 'Turkey'`) müşterileri `customer_name`'e göre **alfabetik** sırala. (Tüm sütunlar)

---

## İpucu: Ayrı Schema Kullanmak

Localinizdeki PostgreSQL'de başka projelerin tablolarıyla karışmasın istiyorsanız (aynı tablo adları başka projelerde de var), bu projenin tablolarını ayrı bir schema'da tutabilirsiniz:

1. `data/questions.py` dosyasının başındaki `schema = 'public'` satırını `schema = 'data1'` yapın.
2. Tabloları kurun (iki yoldan biri):
   - **Terminalden:** `python scripts/init_db.py` — `data1` schema'sını kendisi oluşturur ve tabloları oraya kurar.
   - **pgAdmin ile:** `scripts/setup.sql`'i Query Tool'da açın, en başına şu iki satırı ekleyip tamamını çalıştırın. Bu iki satırı dosyaya **kaydetmeyin** (kaydettiyseniz pushlamadan önce silin):

     ```sql
     CREATE SCHEMA IF NOT EXISTS data1;
     SET search_path TO data1;
     ```
3. Sorgularınızı **schema öneki olmadan** yazın (`data1.` yazmayın). Testler `connect_db()` ile bağlanır ve önce `data1` schema'sına bakar.

pgAdmin'de kendi sorgularınızı denerken Query Tool'un başında bir kez `SET search_path TO data1;` çalıştırın, sonra yine öneksiz yazın.

> Pushlarken `schema = 'data1'` satırını değiştirmenize gerek yok: GitHub'daki otomatik test (CI) `init_db.py` ile tabloları bu schema'da kurar ve testler aynı şekilde çalışır.
