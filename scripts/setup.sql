-- ============================================================
-- data-science-project-1 · Veritabanı kurulumu
--
-- pgAdmin: bu dosyayı Query Tool'da aç ve TAMAMINI tek seferde
-- çalıştır (F5). Komutları tek tek seçip çalıştırma.
-- Terminal: python scripts/init_db.py
--
-- Tekrar çalıştırmak güvenlidir: tablolar her seferinde silinip
-- baştan kurulur, veriler çoğalmaz.
-- ============================================================

-- Önceki çalıştırmalardan ya da diğer projelerden kalan tabloları sil
DROP TABLE IF EXISTS customers, products, orders CASCADE;

CREATE TABLE customers (
    customer_id SERIAL PRIMARY KEY,
    customer_name VARCHAR(100),
    email VARCHAR(100),
    country VARCHAR(50),
    signup_date DATE
);

CREATE TABLE products (
    product_id SERIAL PRIMARY KEY,
    product_name VARCHAR(100),
    price NUMERIC(8,2),
    stock_quantity INTEGER
);

CREATE TABLE orders (
    order_id SERIAL PRIMARY KEY,
    customer_id INTEGER REFERENCES customers(customer_id),
    order_date DATE,
    total_amount NUMERIC(10,2)
);

-- Satırlar bilerek customer_id sırasında eklenmedi: tablonun "doğal" sırası garanti değildir,
-- sıralı sonuç istiyorsan ORDER BY yazmalısın.
INSERT INTO customers (customer_id, customer_name, email, country, signup_date) VALUES
(2, 'Ayşe Yılmaz', 'ayse.yilmaz@example.com', 'Turkey', '2021-05-03'),
(1, 'Ali Veli', 'ali.veli@example.com', 'Turkey', '2022-01-10'),
(3, 'John Doe', 'john.doe@example.com', 'USA', '2020-11-15'),
(5, 'Carlos Mendez', 'carlos.m@example.com', 'Mexico', '2022-07-12'),
(4, 'Emma Brown', 'emma.b@example.co.uk', 'UK', '2023-02-21'),
(6, 'Merve Demir', 'merve.d@example.com', 'Turkey', '2021-09-30'),
(7, 'Can Öztürk', 'ozturk.can@example.com', 'Turkey', '2022-03-25');

-- customer_id'leri elle verdiğimiz için SERIAL sayacını en büyük id'ye çek
SELECT setval('customers_customer_id_seq', (SELECT MAX(customer_id) FROM customers));

INSERT INTO products (product_name, price, stock_quantity) VALUES
('Wireless Mouse', 199.90, 30),
('Gaming Keyboard', 499.99, 150),
('USB-C Cable', 49.95, 100),
('27" Monitor', 1899.00, 8),
('Laptop Stand', 329.50, 20),
('Noise-Cancelling Headphones', 1250.75, 5);

INSERT INTO orders (customer_id, order_date, total_amount) VALUES
(1, '2022-01-15', 249.90),
(2, '2022-06-10', 499.99),
(3, '2023-01-05', 1250.75),
(1, '2023-03-12', 199.90),
(4, '2023-07-02', 329.50),
(5, '2023-06-18', 1899.00),
(6, '2021-10-10', 49.95);
