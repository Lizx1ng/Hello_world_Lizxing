print("=== Анализ последовательности ДНК ===")

dna_input = input("Введите последовательность ДНК: ")
dna = dna_input.upper()

print(f"Последовательность в верхнем регистре: {dna}")

count_A = dna.count("A")
count_T = dna.count("T")
count_G = dna.count("G")
count_C = dna.count("C")

print("Подсчёт нуклеотидов:")
print(f"A: {count_A}")
print(f"T: {count_T}")
print(f"G: {count_G}")
print(f"C: {count_C}")

total_length = len(dna_input)
print(f"Общая длина: {total_length} нуклеотидов")

print("Процентное содержание нуклеотидов:")
print(f"A: {count_A / total_length * 100:.2f}%")
print(f"T: {count_T / total_length * 100:.2f}%")
print(f"G: {count_G / total_length * 100:.2f}%")
print(f"C: {count_C / total_length * 100:.2f}%")