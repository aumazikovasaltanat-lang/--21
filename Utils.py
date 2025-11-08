def deposit_plan():
    try:
        zp = float(input("Жалақыңыз (теңге): "))
        dep = float(input("Ай сайын депозитке салатын ақшаңыз: "))

        if zp == 0:
            raise ZeroDivisionError  

        percent = (dep / zp) * 100
        print("Сіз жалақыңыздың", round(percent, 1), "% депозитке салып отырсыз.")

        house = float(input("Орташа баспана бағасы (теңге): "))
        months = house / dep
        print("Болжаммен", round(months, 1), "айда үй алуға жетеді.")

        if percent < 10:
            print("Кеңес: Үнемдеуді арттырыңыз немесе қосымша табыс көзі табыңыз.")
        elif percent < 30:
            print("Жақсы нәтиже! Бірақ шығынды азайтуға тырысыңыз.")
        else:
            print("Тамаша! Мақсатыңызға тез жетесіз.")

    except ZeroDivisionError:
        print("Қате: Жалақы 0 болмауы керек!")
    except ValueError:
        print("Қате: Тек сан енгізіңіз!")

deposit_plan()

def sum_deposits():
    total = sum(d["amount"] for d in deposits)
    print("Барлық депозиттер сомасы:", total, "тг")