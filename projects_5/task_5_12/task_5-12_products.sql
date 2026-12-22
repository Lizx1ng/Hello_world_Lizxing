-- 1. Количество товаров по категориям
SELECT category, COUNT(*)
FROM products
GROUP BY category;

-- 2. Количество товаров по категориям, сортировка по убыванию
SELECT category, COUNT(*) AS product_count
FROM products
GROUP BY category
ORDER BY product_count DESC;
