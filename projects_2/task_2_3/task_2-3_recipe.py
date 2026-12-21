medium_name = input("Введите название питательной среды: ")
agar_concentration = input("Введите концентрацию агара (%): ")
sterilization_temp = input("Введите температуру стерилизации (°C): ")

with open("recipe.txt", "w", encoding="utf-8") as recipe:
    recipe.write(f"{medium_name}\n")
    recipe.write("Параметры:\n")
    recipe.write(f"\t- Концентрация агара: {agar_concentration}%\n")
    recipe.write(f"\t- Температура стерилизации: {sterilization_temp} °C\n")

print("Файл 'recipe.txt' успешно сформирован!")