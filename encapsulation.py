
# Part 2,3 and 4

class BankAccount:
    # Static (class) variable
    total_accounts = 0

    def __init__(self, initial_balance=0):
        # Increment total accounts
        BankAccount.total_accounts += 1
        
        # Private attributes
        self.__account_number = BankAccount.total_accounts
        self.__balance = initial_balance

    # Getter (accessor)
    def get_balance(self):
        return self.__balance

    def get_account_number(self):
        return self.__account_number

    # Mutator: deposit
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
        else:
            print("Deposit amount must be positive")

    # Mutator: withdraw
    def withdraw(self, amount):
        if amount > 0 and self.__balance >= amount:
            self.__balance -= amount
        else:
            print("Transaction denied")


# Subclass: SavingsAccount

class SavingsAccount(BankAccount):
    def __init__(self, initial_balance=0, interest_rate=0.05):
        super().__init__(initial_balance)
        self.interest_rate = interest_rate

    def apply_interest(self):
        interest = self.get_balance() * self.interest_rate
        self.deposit(interest)


# Subclass: VIPAccount

class VIPAccount(BankAccount):
    def __init__(self, initial_balance=0, overdraft_limit=-1000):
        super().__init__(initial_balance)
        self.overdraft_limit = overdraft_limit

    # Overridden withdraw method (polymorphism)
    def withdraw(self, amount):
        if amount > 0 and (self.get_balance() - amount) >= self.overdraft_limit:
            # Access balance through deposit/logic
            new_balance = self.get_balance() - amount
            # Direct update using name mangling (allowed inside class hierarchy)
            self._BankAccount__balance = new_balance
        else:
            print("Transaction denied")

