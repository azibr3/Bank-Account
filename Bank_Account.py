import datetime
class Account:
    def __init__(self, name):
        self.name = name
        self.__balance = 0

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            date_time = datetime.datetime.now()
            main_part = date_time.strftime("%A, %d %B %Y, %I:%M")
            am_pm_part = date_time.strftime("%p").lower()
            formatted_date = main_part + am_pm_part
            print(f"Successfully deposited {amount} on {formatted_date}. Your new balance is {self.balance}")
        else:
            print('Invalid amount. Please enter a value')

    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.__balance -= amount
            date_time = datetime.datetime.now()
            main_part = date_time.strftime("%A, %d %B %Y, %I:%M")
            am_pm_part = date_time.strftime("%p").lower()
            formatted_date = main_part + am_pm_part
            print(f"Successfully withdrawn {amount} on {formatted_date}. Your new balance is {self.balance}")
        elif amount > self.balance:
            print('Sorry, the balance is insufficient.')
        else:
            print('Invalid amount. Please enter a value')

    def check_balance(self):
        print(f"Your current balance is: {self.balance} SAR.")

account_one = Account("Saleh")
account_one.deposit(0)
account_one.deposit(50)
print('---')
account_one.withdraw(60)
account_one.withdraw(20)
print('---')
account_one.check_balance()