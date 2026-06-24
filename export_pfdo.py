import os
import datetime
import time
import xml.etree.ElementTree as ET
from xml.dom import minidom

print("=" * 60)
print("  ФОРМИРОВАНИЕ РЕЕСТРА ПФДО")
print("=" * 60)
print()

# Данные для реестра (имитация)
children = [
    {"fio": "Иванов Иван Иванович", "snils": "123-456-789 01", "certificate": "ПФДО-2026-001"},
    {"fio": "Петрова Анна Сергеевна", "snils": "234-567-890 02", "certificate": "ПФДО-2026-002"},
    {"fio": "Сидоров Максим Алексеевич", "snils": "345-678-901 03", "certificate": "ПФДО-2026-003"},
]

print("📋 Формирование реестра для ПФДО")
print(f"👶 Количество записей: {len(children)}")
print()

# Создание XML-файла
root = ET.Element("Реестр")
root.set("ДатаФормирования", datetime.datetime.now().strftime("%Y-%m-%d"))
root.set("Тип", "Персонифицированное финансирование")

for child in children:
    child_elem = ET.SubElement(root, "Ребенок")
    
    fio_elem = ET.SubElement(child_elem, "ФИО")
    fio_elem.text = child["fio"]
    
    snils_elem = ET.SubElement(child_elem, "СНИЛС")
    snils_elem.text = child["snils"]
    
    cert_elem = ET.SubElement(child_elem, "НомерСертификата")
    cert_elem.text = child["certificate"]
    
    status_elem = ET.SubElement(child_elem, "Статус")
    status_elem.text = "Подтверждён"

# Красивое форматирование XML
xml_str = minidom.parseString(ET.tostring(root, encoding="unicode")).toprettyxml(indent="  ")

# Сохранение на рабочий стол
# Сохранение XML-файла в папке с программой
desktop = os.path.dirname(os.path.abspath(__file__))
filename = os.path.join(desktop, f"pfdo_reestr_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.xml")

with open(filename, "w", encoding="utf-8") as f:
    f.write(xml_str)

print("✅ XML-реестр сохранён на рабочем столе:")
print(f"   📄 {filename}")
print()
print("📄 Содержимое реестра:")
print("-" * 50)
for child in children:
    print(f"   • {child['fio']} | {child['snils']}")
    print(f"     Сертификат: {child['certificate']}")
    print()
print("-" * 50)
print()
print("=" * 60)
print("✅ ФОРМИРОВАНИЕ РЕЕСТРА ЗАВЕРШЕНО!")
print("=" * 60)

input("\nНажми Enter, чтобы закрыть окно...")