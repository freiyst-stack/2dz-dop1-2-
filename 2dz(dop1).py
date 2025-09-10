class BankAccount:
    def __init__(self, account_number, balance=0):
        """
        Конструктор класу BankAccount
        
        Args:
            account_number (str): номер рахунку
            balance (float): початковий баланс (за замовчуванням 0)
        """
        self.account_number = account_number
        self.balance = balance
    
    def deposit(self, amount):
        """
        Додає суму до балансу рахунку
        
        Args:
            amount (float): сума для внесення
            
        Returns:
            float: новий баланс
        """
        if amount > 0:
            self.balance += amount
            print(f"Внесено {amount}. Новий баланс: {self.balance}")
        else:
            print("Сума для внесення повинна бути більше 0")
        return self.balance
    
    def withdraw(self, amount):
        """
        Знімає суму з балансу рахунку (з перевіркою достатності коштів)
        
        Args:
            amount (float): сума для зняття
            
        Returns:
            float: новий баланс або None якщо операція не виконана
        """
        if amount <= 0:
            print("Сума для зняття повинна бути більше 0")
            return None
        
        if self.balance >= amount:
            self.balance -= amount
            print(f"Знято {amount}. Новий баланс: {self.balance}")
            return self.balance
        else:
            print(f"Недостатньо коштів. Поточний баланс: {self.balance}, потрібно: {amount}")
            return None
    
    def get_balance(self):
        """Повертає поточний баланс"""
        return self.balance
    
    def __str__(self):
        """Повертає рядкове представлення рахунку"""
        return f"Рахунок {self.account_number}: баланс = {self.balance}"

if __name__ == "__main__":
    account = BankAccount("UA1234567890", 1000)
    print(account)
    account.deposit(500)
    account.withdraw(300)
    account.withdraw(2000)
    account.withdraw(-100)
    print(f"Поточний баланс: {account.get_balance()}")
