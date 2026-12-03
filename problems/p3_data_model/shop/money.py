"""Money as whole cents in one currency."""
from functools import total_ordering

@total_ordering
class Money:
    def __init__(self, cents, currency="USD"):
        self.cents = cents
        self.currency = currency

    def plus(self, other):
        if other.currency != self.currency:
            raise ValueError("currency mismatch")
        return Money(self.cents + other.cents, self.currency)

    def display(self):
        return f"{self.cents // 100}.{self.cents % 100:02d} {self.currency}"

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return (self.cents, self.currency) == (other.cents, other.currency)
    
    def __hash__(self):
        return hash((self.cents, self.currency))

    def __lt__(self, other):
        if self.currency == other.currency:
            if self.cents < other.cents:
                return True
            return False
        else:
            raise ValueError()
    
    def __repr__(self):
        return f"Money({self.cents}, '{self.currency}')"
    
        

