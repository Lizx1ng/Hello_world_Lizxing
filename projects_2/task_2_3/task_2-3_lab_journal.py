researcher_name = input("ФИО исследователя: ")
experiment_date = input("Дата: ")
experiment_name = input("Название эксперимента: ")
conclusion = input("Вывод: ")

conclusion_lines = [conclusion[i:i + 45] for i in range(0, len(conclusion), 45)]

width = 52

with open("journal.txt", "w", encoding="utf-8") as journal:
    journal.write("+" + "-" * (width - 2) + "+\n")
    journal.write(f"| {'Электронный лабораторный журнал':<{width - 4}} |\n")
    journal.write("+" + "-" * (width - 2) + "+\n")
    journal.write(f"| {'ФИО исследователя':<17}: {researcher_name:<{width - 23}} |\n")
    journal.write(f"| {'Дата':<17}: {experiment_date:<{width - 23}} |\n")
    journal.write(f"| {'Эксперимент':<17}: {experiment_name:<{width - 23}} |\n")
    journal.write("+" + "-" * (width - 2) + "+\n")
    journal.write(f"| {'Вывод:':<{width - 4}} |\n")
    for line in conclusion_lines:
        journal.write(f"| {line:<{width - 4}} |\n")
    journal.write("+" + "-" * (width - 2) + "+\n")

print("Журнал успешно сохранён в journal.txt")