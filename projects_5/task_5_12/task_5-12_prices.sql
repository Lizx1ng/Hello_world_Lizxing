-- 1. Количество записей в prices для каждого товара
SELECT product_id, COUNT(*)
FROM prices
GROUP BY product_id;

-- 2. Средняя цена для каждого товара
SELECT product_id, AVG(price)
FROM prices
GROUP BY product_id;

-- 3. Минимальная цена для каждого товара
SELECT product_id, MIN(price)
FROM prices
GROUP BY product_id;

-- 4. Максимальная цена для каждого товара
SELECT product_id, MAX(price)
FROM prices
GROUP BY product_id;
