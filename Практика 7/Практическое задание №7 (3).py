PRICE_COFFEE = 120
PRICE_TEA = 80
PRICE_JUICE = 100
PRICE_WATER = 50
PRICE_LEMONADE = 90

print("☕ МЕНЮ КАФЕ ☕")
print(f"1. Кофе ☕ - {PRICE_COFFEE} руб")
print(f"2. Чай 🍵 - {PRICE_TEA} руб")
print(f"3. Сок 🧃 - {PRICE_JUICE} руб")
print(f"4. Вода 💧 - {PRICE_WATER} руб")
print(f"5. Лимонад 🥤 - {PRICE_LEMONADE} руб")
print()

drink = input("Введите номер напитка (1-5) или его название: ").strip().lower()

match drink:
    case "1" | "кофе":
        name = "Кофе ☕"
        price = PRICE_COFFEE
    case "2" | "чай":
        name = "Чай 🍵"
        price = PRICE_TEA
    case "3" | "сок":
        name = "Сок 🧃"
        price = PRICE_JUICE
    case "4" | "вода":
        name = "Вода 💧"
        price = PRICE_WATER
    case "5" | "лимонад":
        name = "Лимонад 🥤"
        price = PRICE_LEMONADE
    case _:
        name = ""

match name:
    case "":
        print()
        print(f"❌ Ошибка: напиток \"{drink}\" не найден в меню")
    case _:
        count_text = input("Введите количество порций: ").strip()
        if count_text.isdigit():
            count = int(count_text)
        else:
            count = 0
        code = input("Введите код скидки (если нет, нажмите Enter): ").strip().upper()

        match code:
            case "":
                discount = 0
            case "STUDENT":
                discount = 20
            case _:
                discount = 0

        match count:
            case 0:
                print()
                print(f"❌ Ошибка: некорректное количество порций \"{count_text}\"")
            case _:
                if count % 10 == 1 and count % 100 != 11:
                    word = "порция"
                elif count % 10 >= 2 and count % 10 <= 4 and (count % 100 < 10 or count % 100 > 20):
                    word = "порции"
                else:
                    word = "порций"

                total = price * count
                discount_sum = total * discount // 100
                final = total - discount_sum

                print()
                print("╔" + "═" * 39 + "╗")
                print("║" + "🧾 КВИТАНЦИЯ КАФЕ 🧾".center(35) + "║")
                print("╚" + "═" * 39 + "╝")
                print()
                print(f"Товар: {name}")
                print(f"Цена за порцию: {price} руб")
                print(f"Количество: {count} {word}")
                print(f"Сумма: {total} руб")
                if discount > 0:
                    print()
                    print(f"Скидка \"{code}\" ({discount}%): -{discount_sum} руб")
                elif code != "":
                    print()
                    print(f"Скидка: код \"{code}\" не найден")
                print()
                print("═" * 30)
                print(f"💰 К ОПЛАТЕ: {final} руб")
                print("═" * 30)
