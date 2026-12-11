import sqlite3

connection = sqlite3.connect("coffee.sqlite")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS coffee (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sort_name TEXT NOT NULL,
    roast_degree TEXT NOT NULL,
    ground_or_beans TEXT NOT NULL,
    taste_description TEXT,
    price REAL NOT NULL,
    package_volume TEXT NOT NULL
)
""")

cursor.execute("DELETE FROM coffee")

data = [
    ("Арабика Эфиопия", "Светлая", "В зёрнах", "Цветочные ноты, цитрус, лёгкая кислинка", 890.0, "250 г"),
    ("Арабика Бразилия", "Средняя", "Молотый", "Шоколад, орех, карамель", 650.0, "250 г"),
    ("Робуста Индонезия", "Тёмная", "В зёрнах", "Плотное тело, горький шоколад, древесные ноты", 720.0, "500 г"),
    ("Смесь Итальянская", "Тёмная", "Молотый", "Интенсивный, пряный, тёмный шоколад", 950.0, "1 кг"),
    ("Арабика Колумбия", "Средняя", "В зёрнах", "Красные ягоды, мёд, сбалансированная кислотность", 990.0, "250 г"),
]

cursor.executemany("""
INSERT INTO coffee (sort_name, roast_degree, ground_or_beans, taste_description, price, package_volume)
VALUES (?, ?, ?, ?, ?, ?)
""", data)

connection.commit()
connection.close()
