-- Увеличить цену на 5% для product_id <= 5 и цены меньше 10000
UPDATE prices
SET price = price * 1.05
WHERE product_id <= 5 AND price < 10000;
