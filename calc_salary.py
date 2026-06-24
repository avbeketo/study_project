import os
import datetime
import time

print("=" * 60)
print("  РАСЧЁТ ЗАРАБОТНОЙ ПЛАТЫ ПЕДАГОГОВ")
print("=" * 60)
print()

# Данные о педагогах и посещаемости (имитация)
teachers = [
    {"name": "Иванова М.А.", "hours": 42, "rate": 500},
    {"name": "Петров С.В.", "hours": 36, "rate": 550},
    {"name": "Сидорова Е.Н.", "hours": 28, "rate": 480},
]

print("👨‍🏫 Расчёт за месяц: Июнь 2026")
print()

print("📊 Данные по педагогам:")
print("-" * 50)
total_salary = 0
for t in teachers:
    salary = t["hours"] * t["rate"]
    total_salary += salary
    print(f"   {t['name']}: {t['hours']} ч × {t['rate']} руб = {salary} руб")
    time.sleep(0.5)

print("-" * 50)
print(f"💰 ИТОГО ЗАРПЛАТА: {total_salary} руб.")
print()

# Сохранение CSV-файла для 1С
# Сохранение CSV-файла для 1С в папке с программой
desktop = os.path.dirname(os.path.abspath(__file__))
filename = os.path.join(desktop, f"salary_export_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.csv")

with open(filename, "w", encoding="utf-8") as f:
    f.write("Педагог,Часы,Ставка,Начислено\n")
    for t in teachers:
        salary = t["hours"] * t["rate"]
        f.write(f"{t['name']},{t['hours']},{t['rate']},{salary}\n")
    f.write(f"ИТОГО,,,{total_salary}\n")

print("✅ Файл для 1С сохранён на рабочем столе:")
print(f"   📄 {filename}")
print()
print("=" * 60)
print("✅ РАСЧЁТ ЗАРПЛАТЫ ЗАВЕРШЁН!")
print("=" * 60)

input("\nНажми Enter, чтобы закрыть окно...")