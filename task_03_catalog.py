
catalog = [
    {"name": "Ноутбук", "price": 75000},
    {"name": "Мышь", "price": 1500},
    {"name": "Клавиатура", "price": 3500},
]

print("КАТАЛОГ ТОВАРОВ")
print("--------------------")

for item in catalog:
    print("Название:", item["name"])
    print("Цена:", item["price"], "руб.")
    print("--------------------")