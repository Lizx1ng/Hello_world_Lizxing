-- 1. Товары категории «Электроника»
SELECT * FROM products WHERE category = 'Электроника';

-- 2. Товары категории «Одежда», в названии есть «женские»
SELECT * FROM products WHERE category = 'Одежда' AND name LIKE '%женские%';

-- 3. Товары категорий «Продукты» или «Книги»
SELECT * FROM products WHERE category = 'Продукты' OR category = 'Книги';

-- 4. Товары НЕ из категории «Бытовая техника»
SELECT * FROM products WHERE NOT category = 'Бытовая техника';

-- 5. Товары из категорий «Электроника», «Одежда», «Книги»
SELECT * FROM products WHERE category IN ('Электроника', 'Одежда', 'Книги');

-- 6. (Электроника AND название содержит Samsung) OR Бытовая техника
SELECT * FROM products
WHERE (category = 'Электроника' AND name LIKE '%Samsung%')
   OR category = 'Бытовая техника';

-- 7. (категория IN (...) AND id BETWEEN 1 AND 15 AND название не содержит Samsung) OR Книги
SELECT * FROM products
WHERE (category IN ('Электроника', 'Одежда', 'Бытовая техника')
       AND id BETWEEN 1 AND 15
       AND name NOT LIKE '%Samsung%')
   OR category = 'Книги';
