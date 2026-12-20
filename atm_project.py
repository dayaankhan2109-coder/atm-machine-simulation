# ATM Machine Project using Python OOPs

class User:
    def __init__(self, name, card_number, pin, balance):
        self.name = name
        self.card_number = card_number
        self.__pin = pin#private
        self.__balance = balance

    def authenticate(self, pin):
        return self.__pin == pin

    def check_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"₹{amount} deposited successfully.")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount.")
        elif amount > self.__balance:
            print("Insufficient balance.")
        else:
            self.__balance -= amount
            print(f"₹{amount} withdrawn successfully.")

    def change_pin(self, old_pin, new_pin):
        if self.__pin == old_pin:
            self.__pin = new_pin
            print("PIN changed successfully.")
        else:
            print("Incorrect old PIN.")


class ATM:
    def __init__(self, users):
        self.users = users
        self.current_user = None

    def insert_card(self, card_number, pin):
        user = self.users.get(card_number)
        if user and user.authenticate(pin):
            self.current_user = user
            print(f"\nWelcome, {user.name}!\n")
            return True
        else:
            print("Authentication failed. Invalid card number or PIN.")
            return False

    def show_menu(self):
        while True:
            print("1. Check Balance")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Change PIN")
            print("5. Exit")
            choice = input("Choose an option: ")

            if choice == "1":
                balance = self.current_user.check_balance()
                print(f"Your current balance is ₹{balance}")

            elif choice == "2":
                amount = float(input("Enter amount to deposit: "))
                self.current_user.deposit(amount)

            elif choice == "3":
                amount = float(input("Enter amount to withdraw: "))
                self.current_user.withdraw(amount)

            elif choice == "4":
                old_pin = input("Enter your current PIN: ")
                new_pin = input("Enter new PIN: ")
                self.current_user.change_pin(old_pin, new_pin)

            elif choice == "5":
                print("Thank you for using our ATM.")
                break

            else:
                print("Invalid option. Try again.")
            print()  # Blank line for better readability


# Dummy user data
users = {
    "1234": User("Alice", "1234", "0000", 5000),
    "5678": User("Bob", "5678", "1111", 3000),
    "9999": User("Charlie", "9999", "2222", 10000)
}

# ATM Machine Simulation
atm = ATM(users)

print("Welcome to Python Bank ATM!")
card_number = input("Insert your card number: ")
pin = input("Enter your PIN: ")

if atm.insert_card(card_number, pin):
    atm.show_menu()
