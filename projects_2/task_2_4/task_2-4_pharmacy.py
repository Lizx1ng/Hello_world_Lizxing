total_capsules = int(input("Введите общее количество произведенных капсул: "))
capsules_per_pack = int(input("Введите количество капсул в одной упаковке: "))

full_packs = total_capsules // capsules_per_pack
remainder = total_capsules % capsules_per_pack

print("--- Отчет фасовочного цеха ---")
print(f"Полных упаковок: {full_packs}")
print(f"Остаток капсул: {remainder}")
