class Bank:
    
    interest_rate  = 0.07
    total_accounts = 0 
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
        Bank.total_accounts += 1
        
    def deposit(self, amount):
        self.balance = self.balance + amount
        print("You have deposited -", amount)
        print("Your new amount is -", self.balance)
        
    def withdraw(self, amount):
        if amount > self.balance:
            print("Your balance is insufficient to withdraw", amount)
        else:
            self.balance = self.balance - amount
            print("Your new amount is -", self.balance)
        
    def show_balance(self):
        print("Your current balance is -", self.balance)
    
    def apply_interest(self):
        interest = Bank.interest_rate * self.balance
        print("We have applied", interest, "interest")
        self.balance -= interest
    
user1 = Bank("Dotayn", 1000)
user2 = Bank("Abebe", 5000)


user1.show_balance()
user1.deposit(500)
user1.apply_interest()
user1.show_balance()
print("Currently there are", Bank.total_accounts, "Bank accounts")