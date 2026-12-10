import random
status = input("Введите статус заказа: ").strip().lower()
match status:
    case "pending":
        print("📦 СТАТУС ВАШЕГО ЗАКАЗА 📦")
        print(f"Статус: В ожидании ⏳")
        print(f"Описание: Заказ принят и ждет подтверждения")
        print(f"Примерное время: {random.randint(1, 3)} ч")
    case "processing":
        print("📦 СТАТУС ВАШЕГО ЗАКАЗА 📦")
        print(f"Статус: В обработке 📦")
        print(f"Описание: Заказ собирается и готовится к отправке")
        print(f"Примерное время: {random.randint(1, 2)} дня")
    case "shipped":
        print("📦 СТАТУС ВАШЕГО ЗАКАЗА 📦")
        print(f"Статус: Отправлено ✈️")
        print(f"Описание: Ваш заказ находится в пути к вам")
        print(f"Примерное время: {random.randint(2, 5)} дней")
        print(f"Рекомендация: Следите за уведомлениями о доставке")
    case "delivered":
        print("📦 СТАТУС ВАШЕГО ЗАКАЗА 📦")
        print(f"Статус: Доставлено ✅")
        print(f"Описание: Заказ доставлен и передан вам")
        print(f"Примерное время: 0 дней")
    case "cancelled":
        print("📦 СТАТУС ВАШЕГО ЗАКАЗА 📦")
        print(f"Статус: Отменено 🚫")
        print(f"Описание: Заказ был отменен")
        print(f"Примерное время: -")
    case _:
        print(f"❌ Ошибка: Неизвестный статус \"{status}\"")
        print("Доступные статусы: pending, processing, shipped, delivered, cancelled")
