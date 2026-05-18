class Expense():
    
    currency = "USD"
    
    def __init__(self, amount: float, category: str, description: str) -> None:
        self.amount = amount
        self.category = category
        self.description = description
    
    def __str__(self) -> str:
        return (f"{self.category} | {self.description} | {self.amount}")
    
    def __repr__(self) -> str:
        return (f"Expense(amount={self.amount}, category='{self.category}', description='{self.description}')")
    
    def __eq__(self, other: object) -> bool:
        
        if not isinstance(other, Expense):
            return NotImplemented
        
        return (
            self.amount == other.amount and
            self.category == other.category and
            self.description == other.description 
        )
    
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
    
e1 = Expense(4.50, "Food", "Coffee")
e2 = Expense(4.50, "Food", "Coffee")
e3 = Expense(12.00, "Transport", "Taxi")

print(e1) 
print(repr(e1))
print (e1 == e2)
print (e1 == e3)
print (e1 == 1)