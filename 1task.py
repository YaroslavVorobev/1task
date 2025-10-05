print("Какая температура на улице?")
temp = input("Введите температру: ")
temp = int(temp)
if temp > 20 and temp < 30:
    osadki = input("На улице есть осадки? напишите да\нет: ")
    if osadki == "да":
        print("Футболку, шорты, дождевик")
    elif osadki == "нет":
        print("Футболка, шорты")
    else:
        print("Неправильная команда")
else:
    if temp > 0:
        osadki = input("На улице есть осадки? напишите да\нет: ")
        if osadki == "да":
            osadki1 = input("На улице сильные осадки? напишите да\нет: ")
            if osadki1 == "да":
                print("Пальто, резиновые сапоги и зонт")
            elif osadki1 == "нет":
                print("Пальто и дождевик")
            else:
                print("Неправильная команда")
        elif osadki == "нет":
            print("Пальто")
        else:
            print("Неправильная команда")
    else:
        print("Пуховик")