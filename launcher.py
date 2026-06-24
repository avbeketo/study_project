import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import datetime
import xml.etree.ElementTree as ET
from xml.dom import minidom

# ============ ЦВЕТА И СТИЛИ ============
BG_COLOR = "white"
BG_FRAME = "#f8f9fa"
BTN_BLUE = "#3498db"
BTN_GREEN = "#2ecc71"
BTN_ORANGE = "#e67e22"
BTN_RED = "#e74c3c"
BTN_PURPLE = "#8b5cf6"
TEXT_DARK = "#2c3e50"
TEXT_GRAY = "#7f8c8d"
TEXT_LIGHT = "#bdc3c7"
BORDER_COLOR = "#d1d9e6"

FONT_TITLE = ("Arial", 16, "bold")
FONT_SUB = ("Arial", 10)
FONT_BTN = ("Arial", 11)
FONT_OUTPUT = ("Consolas", 10)
FONT_FOOTER = ("Arial", 8)

# ============ ГЛОБАЛЬНЫЕ ПЕРЕМЕННЫЕ ============
current_file_content = ""
current_file_name = ""

# ============ ФУНКЦИЯ ДЛЯ СОЗДАНИЯ КРАСИВОГО ЗАГОЛОВКА ============

def create_header(window, icon, title, subtitle, color):
    header_line = tk.Frame(window, bg=color, height=5)
    header_line.pack(fill=tk.X)
    header_line.pack_propagate(False)
    
    tk.Label(
        window,
        text=f"{icon} {title}",
        font=FONT_TITLE,
        bg=BG_COLOR,
        fg=TEXT_DARK
    ).pack(pady=(20, 5))
    
    tk.Label(
        window,
        text=subtitle,
        font=FONT_SUB,
        bg=BG_COLOR,
        fg=TEXT_GRAY
    ).pack(pady=(0, 15))

# ============ ФУНКЦИЯ ДЛЯ СОЗДАНИЯ КРАСИВОЙ КАРТОЧКИ ============

def create_card(parent, title, color, bg_color=None, padx=10, pady=10):
    if bg_color is None:
        bg_color = BG_COLOR
    
    card = tk.Frame(parent, bg=bg_color, relief=tk.RIDGE, bd=1, highlightcolor=color)
    card.pack(fill=tk.X, pady=5, padx=5)
    
    line = tk.Frame(card, bg=color, height=3)
    line.pack(fill=tk.X)
    
    if title:
        title_frame = tk.Frame(card, bg=bg_color)
        title_frame.pack(fill=tk.X, pady=(8, 5), padx=10)
        tk.Label(
            title_frame,
            text=title,
            font=FONT_SUB,
            bg=bg_color,
            fg=TEXT_DARK,
            anchor="w"
        ).pack(side=tk.LEFT)
    
    content_frame = tk.Frame(card, bg=bg_color, padx=padx, pady=pady)
    content_frame.pack(fill=tk.X)
    
    return content_frame

# ============ ФУНКЦИЯ ДЛЯ КНОПКИ ЗАКРЫТЬ ============

def add_close_button(window):
    """Добавляет кнопку закрытия внизу окна"""
    tk.Button(
        window,
        text="✕ Закрыть",
        font=FONT_BTN,
        bg=BTN_RED,
        fg="white",
        width=15,
        height=1,
        command=window.destroy
    ).pack(pady=10)

# ============ ФУНКЦИИ ДЛЯ ДАННЫХ ============

def get_sync_data():
    return [
        {"id": 101, "child": "Иванов Иван", "course": "Робототехника", "status": "новая"},
        {"id": 102, "child": "Петрова Анна", "course": "Программирование", "status": "новая"},
        {"id": 103, "child": "Сидоров Максим", "course": "Изо", "status": "в обработке"},
    ]

def get_pfdo_data():
    return [
        {"fio": "Иванов Иван Иванович", "snils": "123-456-789 01", "certificate": "ПФДО-2026-001"},
        {"fio": "Петрова Анна Сергеевна", "snils": "234-567-890 02", "certificate": "ПФДО-2026-002"},
        {"fio": "Сидоров Максим Алексеевич", "snils": "345-678-901 03", "certificate": "ПФДО-2026-003"},
    ]

# ============================================================
#  ОКНО СИНХРОНИЗАЦИИ
# ============================================================

def open_sync_window():
    window = tk.Toplevel(root)
    window.title("Синхронизация с Навигатором")
    window.geometry("620x600")
    window.resizable(False, False)
    window.configure(bg=BG_COLOR)
    
    create_header(window, "📥", "Синхронизация с Навигатором", 
                  "Загрузка новых заявок из API", BTN_BLUE)
    
    canvas = tk.Canvas(window, bg=BG_COLOR, highlightthickness=0)
    scrollbar = tk.Scrollbar(window, orient="vertical", command=canvas.yview)
    scrollable_frame = tk.Frame(canvas, bg=BG_COLOR)
    
    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )
    
    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)
    
    data = get_sync_data()
    
    stat_card = create_card(scrollable_frame, "📊 Статистика", BTN_BLUE)
    tk.Label(
        stat_card,
        text=f"Всего новых заявок: {len(data)}",
        font=("Arial", 11, "bold"),
        bg=BG_COLOR,
        fg=TEXT_DARK,
        anchor="w"
    ).pack(fill=tk.X, pady=5)
    
    for item in data:
        card = create_card(scrollable_frame, f"Заявка №{item['id']}", BTN_BLUE, BG_FRAME)
        info_frame = tk.Frame(card, bg=BG_FRAME)
        info_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(
            info_frame,
            text=f"👤 ФИО: {item['child']}",
            font=("Arial", 10),
            bg=BG_FRAME,
            fg=TEXT_DARK,
            anchor="w"
        ).pack(fill=tk.X, pady=1)
        
        tk.Label(
            info_frame,
            text=f"📚 Курс: {item['course']}",
            font=("Arial", 10),
            bg=BG_FRAME,
            fg=TEXT_GRAY,
            anchor="w"
        ).pack(fill=tk.X, pady=1)
        
        status_color = BTN_BLUE if item['status'] == "новая" else BTN_ORANGE
        tk.Label(
            info_frame,
            text=f"📌 Статус: {item['status']}",
            font=("Arial", 10),
            bg=BG_FRAME,
            fg=status_color,
            anchor="w"
        ).pack(fill=tk.X, pady=1)
        
        tk.Frame(info_frame, bg="#e9edf2", height=1).pack(fill=tk.X, pady=3)
    
    canvas.pack(side="left", fill="both", expand=True, padx=10, pady=5)
    scrollbar.pack(side="right", fill="y")
    
    file_content = (
        "ОТЧЁТ О СИНХРОНИЗАЦИИ\n"
        f"Дата: {datetime.datetime.now().strftime('%d.%m.%Y %H:%M')}\n"
        "─" * 50 + "\n" +
        "\n".join([f"{item['child']} | {item['course']} | {item['status']}" for item in data]) +
        f"\n─" * 50 + f"\nВсего заявок: {len(data)}"
    )
    filename = f"sync_report_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    
    file_card = create_card(window, "📄 Скачать отчёт", BTN_BLUE, BG_FRAME)
    
    tk.Label(
        file_card,
        text=filename,
        font=FONT_SUB,
        bg=BG_FRAME,
        fg=BTN_BLUE,
        anchor="w"
    ).pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
    
    tk.Button(
        file_card,
        text="⬇ Скачать",
        font=FONT_SUB,
        bg=BTN_BLUE,
        fg="white",
        padx=20,
        pady=6,
        command=lambda: download_file_from_window(file_content, filename)
    ).pack(side=tk.RIGHT, padx=5)
    
    add_close_button(window)

# ============================================================
#  ОКНО ПФДО
# ============================================================

def open_pfdo_window():
    window = tk.Toplevel(root)
    window.title("Реестр ПФДО")
    window.geometry("620x600")
    window.resizable(False, False)
    window.configure(bg=BG_COLOR)
    
    create_header(window, "📄", "Формирование реестра ПФДО", 
                  "Персонифицированное финансирование", BTN_PURPLE)
    
    canvas = tk.Canvas(window, bg=BG_COLOR, highlightthickness=0)
    scrollbar = tk.Scrollbar(window, orient="vertical", command=canvas.yview)
    scrollable_frame = tk.Frame(canvas, bg=BG_COLOR)
    
    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )
    
    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)
    
    children = get_pfdo_data()
    
    stat_card = create_card(scrollable_frame, "📊 Статистика", BTN_PURPLE)
    tk.Label(
        stat_card,
        text=f"Всего записей в реестре: {len(children)}",
        font=("Arial", 11, "bold"),
        bg=BG_COLOR,
        fg=TEXT_DARK,
        anchor="w"
    ).pack(fill=tk.X, pady=5)
    
    for child in children:
        card = create_card(scrollable_frame, "👶 Ребенок", BTN_PURPLE, BG_FRAME)
        info_frame = tk.Frame(card, bg=BG_FRAME)
        info_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(
            info_frame,
            text=f"👤 ФИО: {child['fio']}",
            font=("Arial", 10),
            bg=BG_FRAME,
            fg=TEXT_DARK,
            anchor="w"
        ).pack(fill=tk.X, pady=1)
        
        tk.Label(
            info_frame,
            text=f"🆔 СНИЛС: {child['snils']}",
            font=("Arial", 10),
            bg=BG_FRAME,
            fg=TEXT_GRAY,
            anchor="w"
        ).pack(fill=tk.X, pady=1)
        
        tk.Label(
            info_frame,
            text=f"🎫 Номер сертификата: {child['certificate']}",
            font=("Arial", 10),
            bg=BG_FRAME,
            fg=TEXT_GRAY,
            anchor="w"
        ).pack(fill=tk.X, pady=1)
        
        tk.Label(
            info_frame,
            text=f"✅ Статус: Подтверждён",
            font=("Arial", 10),
            bg=BG_FRAME,
            fg=BTN_PURPLE,
            anchor="w"
        ).pack(fill=tk.X, pady=1)
        
        tk.Frame(info_frame, bg="#e9edf2", height=1).pack(fill=tk.X, pady=3)
    
    canvas.pack(side="left", fill="both", expand=True, padx=10, pady=5)
    scrollbar.pack(side="right", fill="y")
    
    root_xml = ET.Element("Реестр")
    root_xml.set("ДатаФормирования", datetime.datetime.now().strftime("%Y-%m-%d"))
    
    for child in children:
        elem = ET.SubElement(root_xml, "Ребенок")
        ET.SubElement(elem, "ФИО").text = child["fio"]
        ET.SubElement(elem, "СНИЛС").text = child["snils"]
        ET.SubElement(elem, "НомерСертификата").text = child["certificate"]
        ET.SubElement(elem, "Статус").text = "Подтверждён"
    
    xml_str = minidom.parseString(ET.tostring(root_xml, encoding="unicode")).toprettyxml(indent="  ")
    filename = f"pfdo_reestr_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.xml"
    
    file_card = create_card(window, "📄 Скачать реестр", BTN_PURPLE, BG_FRAME)
    
    tk.Label(
        file_card,
        text=filename,
        font=FONT_SUB,
        bg=BG_FRAME,
        fg=BTN_PURPLE,
        anchor="w"
    ).pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
    
    tk.Button(
        file_card,
        text="⬇ Скачать",
        font=FONT_SUB,
        bg=BTN_PURPLE,
        fg="white",
        padx=20,
        pady=6,
        command=lambda: download_file_from_window(xml_str, filename)
    ).pack(side=tk.RIGHT, padx=5)
    
    add_close_button(window)

# ============================================================
#  ОКНО РАСЧЁТА ЗАРПЛАТЫ
# ============================================================

def open_salary_window():
    window = tk.Toplevel(root)
    window.title("Расчёт зарплаты")
    window.geometry("760x720")
    window.resizable(False, False)
    window.configure(bg=BG_COLOR)
    
    create_header(window, "💰", "Расчёт заработной платы", 
                  "Добавьте педагогов и рассчитайте зарплату", BTN_GREEN)
    
    # ===== Карточка добавления =====
    add_card = create_card(window, "➕ Добавить педагога", BTN_GREEN)
    
    entry_name = tk.Entry(
        add_card,
        font=FONT_SUB,
        relief=tk.SOLID,
        bd=2,
        bg=BG_COLOR,
        fg=TEXT_DARK,
        highlightthickness=1,
        highlightcolor=BTN_GREEN,
        highlightbackground=BORDER_COLOR
    )
    entry_name.grid(row=0, column=1, padx=5, pady=8, sticky="ew")
    
    entry_hours = tk.Entry(
        add_card,
        font=FONT_SUB,
        relief=tk.SOLID,
        bd=2,
        bg=BG_COLOR,
        fg=TEXT_DARK,
        highlightthickness=1,
        highlightcolor=BTN_GREEN,
        highlightbackground=BORDER_COLOR
    )
    entry_hours.grid(row=0, column=3, padx=5, pady=8, sticky="ew")
    
    entry_rate = tk.Entry(
        add_card,
        font=FONT_SUB,
        relief=tk.SOLID,
        bd=2,
        bg=BG_COLOR,
        fg=TEXT_DARK,
        highlightthickness=1,
        highlightcolor=BTN_GREEN,
        highlightbackground=BORDER_COLOR
    )
    entry_rate.grid(row=0, column=5, padx=5, pady=8, sticky="ew")
    
    tk.Label(add_card, text="👨‍🏫 Имя:", bg=BG_COLOR, font=FONT_SUB).grid(row=0, column=0, padx=5, pady=8, sticky="e")
    tk.Label(add_card, text="⏱ Часы:", bg=BG_COLOR, font=FONT_SUB).grid(row=0, column=2, padx=5, pady=8, sticky="e")
    tk.Label(add_card, text="💰 Ставка:", bg=BG_COLOR, font=FONT_SUB).grid(row=0, column=4, padx=5, pady=8, sticky="e")
    
    tk.Button(
        add_card,
        text="➕ Добавить",
        font=FONT_SUB,
        bg=BTN_GREEN,
        fg="white",
        padx=15,
        pady=6,
        command=lambda: add_teacher(entry_name, entry_hours, entry_rate, tree, window)
    ).grid(row=0, column=6, padx=10, pady=8)
    
    tk.Button(
        add_card,
        text="✖ Удалить",
        font=FONT_SUB,
        bg=BTN_RED,
        fg="white",
        padx=15,
        pady=6,
        command=lambda: remove_teacher(tree, window)
    ).grid(row=0, column=7, padx=5, pady=8)
    
    add_card.columnconfigure(1, weight=1)
    add_card.columnconfigure(3, weight=1)
    add_card.columnconfigure(5, weight=1)
    
    # ===== Карточка таблицы =====
    table_card = create_card(window, "👨‍🏫 Список педагогов", BTN_GREEN)
    
    tree_frame = tk.Frame(table_card, bg=BG_COLOR)
    tree_frame.pack(fill=tk.X, pady=5)
    
    tree = ttk.Treeview(tree_frame, columns=("name", "hours", "rate"), show="headings", height=5)
    tree.heading("name", text="👨‍🏫 Педагог")
    tree.heading("hours", text="⏱ Часы")
    tree.heading("rate", text="💰 Ставка (руб)")
    tree.column("name", width=300)
    tree.column("hours", width=80)
    tree.column("rate", width=100)
    tree.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5, pady=5)
    
    scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=tree.yview)
    scrollbar.pack(side=tk.RIGHT, fill="y", padx=5, pady=5)
    tree.configure(yscrollcommand=scrollbar.set)
    
    # ===== Карточка кнопок =====
    btn_card = create_card(window, None, BTN_GREEN, BG_COLOR)
    
    tk.Button(
        btn_card,
        text="🧮 Рассчитать зарплату",
        font=FONT_BTN,
        bg=BTN_ORANGE,
        fg="white",
        padx=30,
        pady=10,
        command=lambda: calculate_salary(tree, output, file_label, window)
    ).pack(side=tk.LEFT, padx=5)
    
    tk.Button(
        btn_card,
        text="🗑 Очистить список",
        font=FONT_BTN,
        bg=BTN_RED,
        fg="white",
        padx=20,
        pady=10,
        command=lambda: clear_teachers(tree, output, file_label, window)
    ).pack(side=tk.LEFT, padx=5)
    
    # ===== Карточка вывода =====
    output_card = create_card(window, "📊 Результат расчёта", BTN_GREEN)
    
    output = tk.Text(
        output_card,
        font=FONT_OUTPUT,
        bg=BG_COLOR,
        fg=TEXT_DARK,
        height=10,
        wrap=tk.WORD,
        relief=tk.FLAT,
        bd=0,
        highlightthickness=0
    )
    output.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
    output.insert(tk.END, "👋 Добавьте педагогов и нажмите «Рассчитать зарплату».")
    
    # ===== Карточка файла =====
    file_card = create_card(window, "📄 Скачать CSV для 1С", BTN_GREEN, BG_FRAME)
    
    file_label = tk.Label(
        file_card,
        text="—",
        font=FONT_SUB,
        bg=BG_FRAME,
        fg=TEXT_GRAY,
        anchor="w"
    )
    file_label.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
    
    tk.Button(
        file_card,
        text="⬇ Скачать",
        font=FONT_SUB,
        bg=BTN_GREEN,
        fg="white",
        padx=20,
        pady=6,
        command=lambda: download_file_from_window(
            getattr(window, 'file_content', ''),
            getattr(window, 'file_name', '')
        )
    ).pack(side=tk.RIGHT, padx=5)
    
    add_close_button(window)

# ============================================================
#  ФУНКЦИИ ДЛЯ РАБОТЫ С ПЕДАГОГАМИ
# ============================================================

def add_teacher(entry_name, entry_hours, entry_rate, tree, window):
    name = entry_name.get().strip()
    hours = entry_hours.get().strip()
    rate = entry_rate.get().strip()
    
    if not name:
        messagebox.showerror("Ошибка", "Введите имя педагога")
        return
    if not hours or not hours.isdigit():
        messagebox.showerror("Ошибка", "Введите корректное количество часов")
        return
    if not rate or not rate.isdigit():
        messagebox.showerror("Ошибка", "Введите корректную ставку")
        return
    
    tree.insert("", "end", values=(name, int(hours), int(rate)))
    entry_name.delete(0, tk.END)
    entry_hours.delete(0, tk.END)
    entry_rate.delete(0, tk.END)
    entry_name.focus()

def remove_teacher(tree, window):
    selected = tree.selection()
    if not selected:
        messagebox.showerror("Ошибка", "Выберите педагога в списке")
        return
    for item in selected:
        tree.delete(item)

def clear_teachers(tree, output, file_label, window):
    if tree.get_children():
        if messagebox.askyesno("Подтверждение", "Очистить список педагогов?"):
            for item in tree.get_children():
                tree.delete(item)
            output.delete(1.0, tk.END)
            output.insert(tk.END, "👋 Список педагогов очищен. Добавьте новых.")
            file_label.config(text="—", fg=TEXT_GRAY)
            window.file_content = ""
            window.file_name = ""

def calculate_salary(tree, output, file_label, window):
    teachers = []
    for item in tree.get_children():
        values = tree.item(item, "values")
        teachers.append({"name": values[0], "hours": int(values[1]), "rate": int(values[2])})
    
    if not teachers:
        messagebox.showerror("Ошибка", "Добавьте хотя бы одного педагога")
        return
    
    output.delete(1.0, tk.END)
    
    output.insert(tk.END, "📊 РАСЧЁТ ЗАРПЛАТЫ ПЕДАГОГОВ:\n")
    output.insert(tk.END, "─" * 50 + "\n\n")
    
    total = 0
    
    for t in teachers:
        salary = t["hours"] * t["rate"]
        total += salary
        
        output.insert(tk.END, f"  👨‍🏫 {t['name']}\n", "name")
        output.insert(tk.END, f"     ⏱ Часы: {t['hours']} | 💰 Ставка: {t['rate']} руб.\n", "info")
        output.insert(tk.END, f"     💵 Начислено: {salary} руб.\n", "salary")
        output.insert(tk.END, "  " + "─" * 46 + "\n\n")
    
    output.insert(tk.END, f"💰 ИТОГО ЗАРПЛАТА: {total} руб.\n", "total")
    
    output.tag_config("name", font=("Arial", 11, "bold"), foreground=TEXT_DARK)
    output.tag_config("info", font=("Arial", 10), foreground=TEXT_GRAY)
    output.tag_config("salary", font=("Arial", 10, "bold"), foreground=BTN_GREEN)
    output.tag_config("total", font=("Arial", 14, "bold"), foreground=BTN_ORANGE)
    
    file_content = (
        "Педагог,Часы,Ставка,Начислено\n" +
        "\n".join([f"{t['name']},{t['hours']},{t['rate']},{t['hours'] * t['rate']}" for t in teachers]) +
        f"\nИТОГО,,,{total}"
    )
    file_name = f"salary_export_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    
    window.file_content = file_content
    window.file_name = file_name
    file_label.config(text=file_name, fg=BTN_GREEN)

# ============================================================
#  ОБЩАЯ ФУНКЦИЯ ДЛЯ СКАЧИВАНИЯ
# ============================================================

def download_file_from_window(content, filename):
    if not content:
        messagebox.showwarning("Нет данных", "Сначала сгенерируйте данные.")
        return
    
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        initialfile=filename or "report.txt",
        filetypes=[("Все файлы", "*.*"), ("Текстовые файлы", "*.txt"), ("CSV", "*.csv"), ("XML", "*.xml")]
    )
    
    if file_path:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)
        messagebox.showinfo("Успешно", f"Файл сохранён:\n{file_path}")

# ============================================================
#  ГЛАВНОЕ ОКНО (МЕНЮ)
# ============================================================

root = tk.Tk()
root.title("Автоматизация учёта — ИП Насирова М.В.")
root.geometry("480x430")
root.resizable(False, False)
root.configure(bg=BG_COLOR)

top_line = tk.Frame(root, bg=BTN_BLUE, height=5)
top_line.pack(fill=tk.X)
top_line.pack_propagate(False)

tk.Label(
    root,
    text="🚀 Панель управления интеграцией",
    font=FONT_TITLE,
    bg=BG_COLOR,
    fg=TEXT_DARK
).pack(pady=(25, 5))

tk.Label(
    root,
    text="ИП Насирова М.В. — Дополнительное образование детей",
    font=FONT_SUB,
    bg=BG_COLOR,
    fg=TEXT_GRAY
).pack(pady=(0, 25))

tk.Button(
    root,
    text="📥 Забрать заявки из Навигатора",
    font=FONT_BTN,
    bg=BTN_BLUE,
    fg="white",
    width=32,
    height=2,
    command=open_sync_window
).pack(pady=5)

tk.Button(
    root,
    text="💰 Рассчитать заработную плату",
    font=FONT_BTN,
    bg=BTN_GREEN,
    fg="white",
    width=32,
    height=2,
    command=open_salary_window
).pack(pady=5)

tk.Button(
    root,
    text="📄 Сформировать реестр ПФДО",
    font=FONT_BTN,
    bg=BTN_PURPLE,
    fg="white",
    width=32,
    height=2,
    command=open_pfdo_window
).pack(pady=5)

tk.Label(
    root,
    text="Разработано в рамках производственной практики",
    font=FONT_FOOTER,
    bg=BG_COLOR,
    fg=TEXT_LIGHT
).pack(side=tk.BOTTOM, pady=(10, 0))

tk.Label(
    root,
    text="Попова П.Е., группа ИСП-32",
    font=FONT_FOOTER,
    bg=BG_COLOR,
    fg=TEXT_LIGHT
).pack(side=tk.BOTTOM, pady=(0, 15))

root.mainloop()