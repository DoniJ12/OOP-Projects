class Expense():
    
    currency = "USD"
    
    def __init__(self, amount: float, category: str, description: str) -> None:
        self.amount = amount
        self.category = category
        self.description = description
        
    @property
    def amount(self) -> float:
        return self._amount
    
    @amount.setter
    def amount(self, value:float) -> None:
        if value <= 0:
            raise ValueError("Amount must be a positive value")
        
        self._amount = value
    
    def is_expensive(self) -> bool:
        return self.amount > 100
    
    @classmethod    
    def reset_currency(cls) -> None:
        cls.currency = "USD"
    
    @staticmethod   
    def categories(amount:float) -> str:
        if amount <= 20:
            return "low"
        elif amount <= 100:
            return "medium"
        else:
            return "high"
        
                 
    def summary(self) -> str :
        return f"{self.category} {self.description} {self.currency} {self.amount:.2f}"
    
obj1 = Expense(4.10, "Food", "Coffee")
obj2 = Expense(12.00, "Transport", "Taxi")
obj3 = Expense(102.00, "Food", "Stake")

print(obj1.amount)
obj1.amount = 5.34
print(obj1.amount)

