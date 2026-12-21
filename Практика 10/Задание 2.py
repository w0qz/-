for bulls in range(11):
    for cows in range(21):
        for calves in range(101):
            if 10 * bulls + 5 * cows + 0.5 * calves  == 100 and bulls + cows + calves == 100:
                print(f'Быки: {bulls}, Коровы: {cows}, Телята: {calves}')