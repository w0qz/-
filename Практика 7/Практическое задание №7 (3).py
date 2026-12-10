coffee = 120
tea = 80
juice = 100
water = 50
lemonade = 90
print("☕ МЕНЮ КАФЕ ☕")
print(f"1. Кофе ☕ - {coffee} руб")
print(f"2. Чай 🍵 - {tea} руб")
print(f"3. Сок 🧃 - {juice} руб")
print(f"4. Вода 💧 - {water} руб")
print(f"5. Лимонад 🥤 - {lemonade} руб")
drink = input("Введите номер напитка или название: ").strip().lower()
match drink:
    case "1" | "кофе":
        name = "Кофе ☕"
        price = coffee
    case "2" | "чай":
        name = "Чай 🍵"
        price = tea
    case "3" | "сок":
        name = "Сок 🧃"
        price = juice
    case "4" | "вода":
        name = "Вода 💧"
        price = water
    case "5" | "лимонад":
        name = "Лимонад 🥤"
        price = lemonade
    case _:
        name = ""
        price = 0
if name == "":
    print("❌ Такого напитка нет в меню")
else:
    count = input("Введите количество порций: ")
    if count.isdigit():
        count = int(count)
    else:
        count = 0
    code = input("Введите код скидки (если нет, нажмите Enter): ").strip().upper()
    match code:
        case "STUDENT":
            discount = 20
        case _:
            discount = 0
    if count == 0:
        print("❌ Количество порций введено неправильно")
    else:
        if count % 10 == 1 and count % 100 != 11:
            word = "порция"
        elif count % 10 >= 2 and count % 10 <= 4 and (count % 100 < 10 or count % 100 > 20):
            word = "порции"
        else:
            word = "порций"
        total = price * count
        sale = total * discount // 100
        final = total - sale
        print("🧾 КВИТАНЦИЯ КАФЕ 🧾")
        print(f"Товар: {name}")
        print(f"Цена за порцию: {price} руб")
        print(f"Количество: {count} {word}")
        print(f"Сумма: {total} руб")
        if discount > 0:
            print(f"Скидка {code} ({discount}%): -{sale} руб")
        print(f"💰 К ОПЛАТЕ: {final} руб")
