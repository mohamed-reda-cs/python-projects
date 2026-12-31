# menu food & drink
count = 0
total = 0

while count < 2:
    try:  # محاولة قراءة الأرقام بأمان
        choice = int(input("choice 1- foods  or  2- drink: "))

        if choice in range(1, 3):
            match choice:
                case 1:
                    print("1- pizza \n2- burger \n3- shawerma \n4- fried chicken")
                    Buttons = int(input("choice your food : "))
                    if Buttons in range(1, 5):
                        match Buttons:
                            case 1:
                                print("______pizza 25$")
                                total += 25
                            case 2:
                                print("______burger 15$")
                                total += 15
                            case 3:
                                print("______shawerma 10$")
                                total += 10
                            case 4:
                                print("______fried chicken 30$")
                                total += 30
                        count += 1
                    else:
                        print("try again ")

                case 2:
                    print("1- water \n2- tea \n3- coffee \n4- orange juice")
                    Button = int(input("choice your drink : "))
                    if Button in range(1, 5):
                        match Button:
                            case 1:
                                print("______water 5$")
                                total += 5
                            case 2:
                                print("______tea 5$")
                                total += 5
                            case 3:
                                print("______coffee 10$")
                                total += 10
                            case 4:
                                print("______orange juice 15$")
                                total += 15
                        count += 1
                    else:
                        print("try again ")
        else:
            print("try again ")

    except ValueError:  # في حال الضغط على Enter أو إدخال حروف
        print("Invalid input! Please enter a number.")

print(f"\nTotal price = {total}$")
