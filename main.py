print("=== КОНВЕРТЕР ВАЛЮТ ВІДЬМАКА ===")
print("1. Орени")
print("2. Крони")
print("3. Флорени")

currency = int(input("Оберіть валюту: "))
amount = float(input("Введіть суму: "))

if currency == 1:
    oren = amount
    kron = amount
    floren = amount / 3

elif currency == 2:
    oren = amount
    kron = amount
    floren = amount / 3

elif currency == 3:
    oren = amount * 3
    kron = amount * 3
    floren = amount

else:
    print("Помилка! Невідома валюта.")
    exit()

print("\n=== РЕЗУЛЬТАТ ===")
print(f"Орени: {oren:.2f}")
print(f"Крони: {kron:.2f}")
print(f"Флорени: {floren:.2f}")