
# Программа для расчёта стоимости товара со скидкой

price = float(input("Введите стоимость товара: "))
discount = float(input("Введите скидку в процентах: "))

final_price = price - (price * discount / 100)

print("Стоимость со скидкой:", round(final_price, 2))