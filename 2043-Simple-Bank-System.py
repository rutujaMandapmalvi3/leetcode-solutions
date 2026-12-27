class Bank:

    def __init__(self, balance: list[int]):
        self.balance_hash = {}
        #[10, 100, 20, 50, 30]
        #[0,   1,  2,  3,  4]

        for i, amt in enumerate(balance):
            self.balance_hash[i+1] = amt
        #print("balance_hash: ", self.balance_hash)

    def transfer(self, account1: int, account2: int, money: int) -> bool:
        if account1  in self.balance_hash and account2 in self.balance_hash:
            if self.balance_hash[account1] >= money:
                self.balance_hash[account1] -= money
                self.balance_hash[account2] += money
                return True
            else:
                return False

        else:
            return False

    def deposit(self, account: int, money: int) -> bool:
        if account in self.balance_hash:
            self.balance_hash[account] += money
            return True

        else:
            return False
        

    def withdraw(self, account: int, money: int) -> bool:
        if account in self.balance_hash:
            if self.balance_hash[account] >= money:
                self.balance_hash[account] -= money
                return True
            else:
                return False

        else:
            return False


# Your Bank object will be instantiated and called as such:
# obj = Bank(balance)
# param_1 = obj.transfer(account1,account2,money)
# param_2 = obj.deposit(account,money)
# param_3 = obj.withdraw(account,money)