"""Программа 4: индикатор «много/мало» для каталога."""

catalog = [
    {"name": "Кроссовки", "price": 8500, "qty": 3},
    {"name": "Ботинки", "price": 15000, "qty": 1},
    {"name": "Туфли", "price": 12000, "qty": 5},
    {"name": "Сандалии", "price": 4500, "qty": 8},
    {"name": "Кеды", "price": 6000, "qty": 2},
]

# Сначала товары с большим остатком («много»), потом «мало»
sorted_catalog = sorted(catalog, key=lambda item: item["qty"], reverse=True)

print("Каталог с индикатором:")
for number, item in enumerate(sorted_catalog, start=1):
    indicator = "много" if item["qty"] > 5 else "мало"
    print(f"{number}. {item['name']:<11}— {item['qty']} шт. → {indicator}")
