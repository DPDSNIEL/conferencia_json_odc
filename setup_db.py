import sqlite3

conn = sqlite3.connect("estoque.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS produtos (
        codigo TEXT NOT NULL,
        quantidade INTEGER NOT NULL
    )
""")

cursor.executemany("INSERT INTO produtos VALUES (?, ?)", [
    ("P001", 10),
    ("P001", 5),
    ("P002", 20),
    ("P003", 8),
    ("P003", 2),
])

conn.commit()
conn.close()
print("Banco de dados criado com sucesso.")
