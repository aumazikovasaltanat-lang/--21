#7.1

'''zp = int(input("your salary: "))
ras = int(input("amount of expense: "))
eknm = zp-ras
if eknm>zp:
    print('Siz unemdegen summa:', eknm)
else:
    print('Siz artyq summa qoldandynyz:', abs(eknm))

shygyn = input("Айлық/күндік шығындарыңызды енгізіңіз (үтір арқылы жазыңыз): ").split(",")
print('Сіздің жалпы шығындарыңыз:', shygyn)
print("Қайталанатын шығын тұрлерін алып тастасақ:", set(shygyn))
cnst = ("табыс", "шығын", "үнем")
print('Өзгермеу керек мәліметтер', cnst, ". Бұл сіздің мәліметтеріңіздің қауіпсіздігі мен тұрақтылығы үшін.")

po = input("Қандай шығын түрін іздегіңіз келеді?")
if po in shygyn:
    print("Бұл шығын түрі біздің тізімде бар!")
else:
    print("Ондай шығын түрі табылмады")
    add = input("Бұл шығынды тізімге қосқыңыз келеме? (иә/жоқ): ".lower())
    if add == 'иә':
        shygyn.append(po)
        print("Сәтті түрде тізімге қосылды.", shygyn)
    else:
        print("Жақсы, тізімге ештеңе қосылмады.")


print("Айлық шығындарыңызды нақты есептеп көрейік! Әр санаттың атын және жұмсалған сумманы енгізіңіз:")

shygyn_dict = {}
sany = int(input("Неше түрлі шығын енгізесіз? "))

for i in range(sany):
    s1 = input(str(i+1) + "-шығын атауы: ")
    summ = int(input(s1 + " шығынының сомасы (теңге): "))
    shygyn_dict[s1] = summ

print("Сіздің шығындарыңыз")
for at, aqsha in shygyn_dict.items():
    print(at + ": " + str(aqsha) + " теңге")

jalpy = sum(shygyn_dict.values())
print("Жалпы шығын сомасы:", jalpy, "теңге")

#басы ағылшынша әдемі бастап едім, ағылышыным жетпей қалды

import utils

print("НАПОМИНАНИЕ: СІЗГЕ ШЫҒЫНДАРДЫ ҚЫСҚАРТЫП ҮЙ/КӨЛІККЕ АҚША ЖИНАУ КЕРЕК")
print("СІЗГЕ ДЕПОЗИТ АШУДЫ ҰЫСНАМЫЗ")

utils.deposit_plan() '''

deposits = []

def add_deposit():
    print("Сізде депозит жоқ. Депозит ашқыңыз келеме?")
    answer = input("(иә/жоқ): ").lower()
    if answer == "иә":
        name = input("Депозит атауы: ")
        amount = int(input("Бастапқы сома (тг): "))
        deposits.append({"name": name, "amount": amount})
        print("Депозит сәтті ашылды!")
    else:
        print("Жақсы, кейін ашуға болады.")

def find_deposit():
    choice = input("Депозит іздегіңіз келе ме? (иә/жоқ): ").lower()
    if choice == "иә":
        name = input("Ізделетін депозит атауы: ")
        found = [d for d in deposits if name.lower() in d["name"].lower()]
        if found:
            print("Табылған депозиттер:")
            for d in found:
                print(d["name"], "-", d["amount"], "тг")
        else:
            print("Мұндай депозит табылмады.")
    else:
        print("Іздеу орындалмады.")

def delete_deposit():
    choice = input("Депозитті өшіргіңіз келе ме? (иә/жоқ): ").lower()
    if choice == "иә":
        name = input("Өшірілетін депозит атауы: ")
        for d in deposits:
            if d["name"] == name:
                deposits.remove(d)
                print("Депозит өшірілді!")
                return
        print("Мұндай депозит табылмады.")
    else:
        print("Өшіру орындалмады.")

add_deposit()

def menu():
    print("\nМәзір:")
    print("1 - Депозит қосу")
    print("2 - Депозит іздеу")
    print("3 - Депозит өшіру")
    print("0 - Шығу")

    try:
        n = int(input("Таңдаңыз (0-3): "))
        if n == 1:
            add_deposit()
            menu()   
        elif n == 2:
            find_deposit()
            menu()
        elif n == 3:
            delete_deposit()
            menu()
        elif n == 0:
            print("Бағдарлама аяқталды.")
        else:
            print("Дұрыс таңдау енгізіңіз.")
            menu()
    except ValueError:
        print("Сан енгізу керек!")
        menu()

menu()
def save_data():
    f = open("data.txt", "w", encoding="utf-8")
    text = input("Файлға сақтайтын мәліметіңізді жазыңыз: ")
    f.write(text)
    f.close()
    print("Мәлімет сақталды!")

def read_data():
    try:
        f = open("data.txt", "r", encoding="utf-8")
        print("Файл мазмұны:", f.read())
        f.close()
    except FileNotFoundError:
        print("Файл табылмады!")

save_data()
read_data()