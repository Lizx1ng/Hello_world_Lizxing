operator_name = input("Введите имя оператора: ")
pressure_value = input("Введите текущее значение давления (Па): ")

with open("sensor_log.txt", "w", encoding="utf-8") as log:
    log.write("ОПЕРАТОР\tЗНАЧЕНИЕ\n")
    log.write(f"{operator_name}\t{pressure_value}\n")

print("Данные успешно сохранены в sensor_log.txt")