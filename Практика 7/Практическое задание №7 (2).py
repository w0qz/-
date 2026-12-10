import random

status = input("Введите код статуса заказа (pending, processing, shipped, delivered, cancelled): ").strip().lower()

match status:
    case "pending":
        name = "В ожидании ⏳"
        desc = "Заказ принят и ожидает подтверждения"
        time = f"{random.randint(1, 3)} ч"
        rec = "Ожидайте подтверждения заказа"
    case "processing":
        name = "В обработке 📦"
        desc = "Заказ собирается и готовится к отправке"
        days = random.randint(1, 2)
        rec = "Скоро заказ будет передан в доставку"
    case "shipped":
        name = "Отправлено ✈️"
        desc = "Ваш заказ находится в пути к вам"
        days = random.randint(2, 5)
        rec = "Следите за уведомлениями о доставке"
    case "delivered":
        name = "Доставлено ✅"
        desc = "Заказ доставлен и передан вам"
        days = 0
        rec = "Спасибо за покупку!"
    case "cancelled":
        name = "Отменено 🚫"
        desc = "Заказ был отменён"
        time = "-"
        rec = "Если это ошибка, обратитесь в поддержку"
    case _:
        name = ""

if status in ("processing", "shipped", "delivered"):
    match days:
        case 1:
            time = f"{days} день"
        case 2 | 3 | 4:
            time = f"{days} дня"
        case _:
            time = f"{days} дней"

match name:
    case "":
        print()
        print(f"❌ Ошибка: Неизвестный статус \"{status}\"")
        print("Доступные статусы: pending, processing, shipped, delivered, cancelled")
    case _:
        print()
        print("┌" + "─" * 39 + "┐")
        print("│" + "📦 СТАТУС ВАШЕГО ЗАКАЗА 📦".center(35) + "│")
        print("└" + "─" * 39 + "┘")
        print()
        print(f"Статус: {name}")
        print(f"Описание: {desc}")
        print(f"Примерное время: {time}")
        print(f"Рекомендация: {rec}")
