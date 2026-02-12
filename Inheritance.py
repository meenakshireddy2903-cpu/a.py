class Bank:
    bank_name = "dio"
    branch = "kmr"
    ifsc = "s54d5"
    @classmethod
    def bank_details(cls):
        print(cls.bank_name,cls.branch,cls.ifsc)
#child class
class Bank_Update(Bank):
    def __init__(self,name,balance):
        self.name = name
        self.balance = balance
    def display(self):
        print(self.nme, self.balance)
c1 = Bank_Update("meens", 5000)
Bank_Update.bank_details()
c1.display