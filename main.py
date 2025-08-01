class BankAccount:
    def __init__(self, balance):
        self.__balance = balance
        self.__history = []
    
    def Deposit(self,amount):
        if amount < 0 or amount < 10000:
            return f"Kiasi hiki {amount} hakikubaliwi tafadhari weka kiasi kwanzia 10000 na kuendlea"
        
        self.__balance += amount
        self.__history.append(f"Umeweka kiasi {amount} salio lako jipya ni {self.__balance}")
        return f"Umeweka kiasi {amount} salio lako jipya ni {self.__balance}"
    
    def Get_balance(self):
        self.__history.append(f"Balance yako ni {self.__balance}")
        return f"Balance yako ni {self.__balance}"
    
    def history(self):
        print("-"*20)
        print("Miamala yako")
        for data in self.__history:
            print(data)
        print("-"*20)

    def With_draw(self, amount):
        current_balance = self.__balance
        if amount < 0:
            return f"Kiasi ulichoweka kutoa pesa si sahihi"
        elif current_balance < amount:
            return f"Tafadhari una salio la kutosha kutoa pesa, ongeza salio"
        else:
            current_balance -= amount
            self.__history.append(f"Umetoa kiasi {amount} salio ni {current_balance}")
            return f"Umetoa kiasi {amount} salio ni {current_balance}"


my_account = BankAccount(30000)

while True:
    
    print('''
        1. Toa pesa
        2. Weka pesa
        3. Angalia salio
        4. Angali miamala yako
        5. Toka
    ''')

    user_input = input("Chagua kati (1,2,3,4,5): ")

    match user_input:
        case _ if user_input == "1":
            print("Toa pesa!")
            kiasi = float(input("Weka kiasi kutoa pesa: "))
            print(my_account.With_draw(amount=kiasi))
        case _ if user_input == "2":
            print("Weka pesa")
            kiasi = float(input("Weka kiasi cha pesa unachotaka kuongeza: "))
            print(my_account.Deposit(amount=kiasi))
        case _ if user_input == "3":
            print(my_account.Get_balance())

        case _ if user_input == "4":
            my_account.history()
        case _ if user_input == "5":
            break
        case _:
            print("Invalid input")

