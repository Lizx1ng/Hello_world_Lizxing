import psycopg2
import pandas as pd

connection = psycopg2.connect(
    host="localhost",
    port="5435",
    user="postgres",
    password="student",
    database="student_task"
)
print("✓ Подключение установлено")

query = """
SELECT
    p.name AS product_name,
    p.category,
    pr.price,
    pr.created_at
FROM prices pr
JOIN products p ON pr.product_id = p.id
ORDER BY p.category, p.name
"""
df = pd.read_sql(query, connection)
print(f"\nВсего записей: {len(df)}")
print(df.head(10))

print("\n=== Описательная статистика по цене ===")
print(df['price'].describe().round(2))

metrics = {
    'Среднее (mean)': df['price'].mean(),
    'Медиана (median)': df['price'].median(),
    'Ст. отклонение (std)': df['price'].std(),
    'Минимум (min)': df['price'].min(),
    'Максимум (max)': df['price'].max(),
}
for name, val in metrics.items():
    print(f"  {name:25s}: {val:.2f} руб.")

q1 = df['price'].quantile(0.25)
q2 = df['price'].quantile(0.50)
q3 = df['price'].quantile(0.75)
iqr = q3 - q1

print(f"\nQ1 (25%): {q1:.2f} руб.")
print(f"Q2 (50%): {q2:.2f} руб.")
print(f"Q3 (75%): {q3:.2f} руб.")
print(f"IQR (Q3-Q1): {iqr:.2f} руб.")

print("\nТовары с ценой выше Q3:")
expensive = df[df['price'] > q3][['product_name', 'category', 'price']]
print(expensive.to_string(index=False))

print("\n=== Статистика по категориям ===")
by_category = df.groupby('category')['price'].agg(
    count='count',
    mean='mean',
    median='median',
    std='std'
).round(2).sort_values('mean', ascending=False)
print(by_category.to_string())

print("\n=== Товары с наибольшим разбросом цен ===")
spread = df.groupby('product_name')['price'].agg(
    min_price='min',
    max_price='max'
)
spread['spread'] = spread['max_price'] - spread['min_price']
spread = spread.sort_values('spread', ascending=False).head(5)
print(spread.to_string())

connection.close()
