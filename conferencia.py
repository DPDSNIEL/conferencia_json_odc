import json
import sqlite3

with open("dados.json") as f:
    itens_json = json.load(f)

conn = sqlite3.connect("estoque.db")
cursor = conn.cursor()

print(f"{'Código':<10} {'JSON':>10} {'Banco':>10} {'Status'}")
print("-" * 45)

for item in itens_json:
    codigo = item["codigo"]
    qtd_json = item["quantidade_total"]

    cursor.execute(
        "SELECT COALESCE(SUM(quantidade), 0) FROM produtos WHERE codigo = ?",
        (codigo,)
    )
    qtd_banco = cursor.fetchone()[0]

    status = "✅ OK" if qtd_json == qtd_banco else "❌ DIVERGENTE"
    print(f"{codigo:<10} {qtd_json:>10} {qtd_banco:>10}  {status}")

conn.close()
