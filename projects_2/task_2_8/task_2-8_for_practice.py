print("=== Цикл по списку [1, 2, 3] ===")
for i in [1, 2, 3]:
    print(i)

print("\n=== Цикл по строке 'HELLO' ===")
for letter in "HELLO":
    print(letter)

print("\n=== Цикл по строке 'CODE' ===")
word = "CODE"
for letter in word:
    print(letter)

print("\n=== Цикл по списку файлов ===")
files = ["a.txt", "b.txt", "c.txt"]
for name in files:
    print(name)

print("\n=== Обе строки внутри цикла ===")
for i in [1, 2, 3]:
    print(i)
    print("done")

print("\n=== 'done' после цикла ===")
for i in [1, 2, 3]:
    print(i)
print("done")