"""
class Bank:
    # ---- Static (class-level) members ----
    id = 1001
    name = "Meenakshi"
    bname = "IOB"
    loc = "Kompally"

# ---- Object 1 ----
b1 = Bank()
b1.acc = "Personal"
b1.atm = "Yes"
b1.savings = 1234
b1.branch = "Hyderabad"
b1.ifsc = "IOB0001"

# ---- Object 2 ----
b2 = Bank()
b2.acc = "Dependent"
b2.atm = "No"
b2.savings = 125874
b2.branch = "Secunderabad"
b2.ifsc = "IOB0002"

# ---- Object 3 ----
b3 = Bank()
b3.acc = "Family"
b3.atm = "Yes"
b3.savings = 456987
b3.branch = "Kompally"
b3.ifsc = "IOB0003"

# ---- Object 4 ----
b4 = Bank()
b4.acc = "ABC"
b4.atm = "Yes"
b4.savings = 478965
b4.branch = "Medchal"
b4.ifsc = "IOB0004"

# ---- Object 5 ----
b5 = Bank()
b5.acc = "XYZ"
b5.atm = "Yes"
b5.savings = 5698745
b5.branch = "Madhapur"
b5.ifsc = "IOB0005"

print(b1.acc)
print(b1.atm)
print(b1.savings)
print(b1.branch)
print(b1.ifsc)
"""
"""
class Bank:
    id = 1001
    name = "Meenakshi"
    bname = "IOB"
    loc = "Kompally"
    def getdata(obj, acc, atm, savings, branch, ifsc):
        obj.acc = acc
        obj.atm = atm
        obj.savings = savings
        obj.branch = branch
        obj.ifsc = ifsc
ob1 = Bank()
ob1.getdata("Personal", "Yes", 1234, "Hyderabad", "IOB0001")

# ---- Object 2 (user input) ----
ob2 = Bank()
ob2.getdata("Family", "Yes", 456987, "Kompally", "IOB0003")  # NO arguments

# ---- Object 3, 4, 5 (you can choose either style) ----
ob3 = Bank()
ob3.getdata("Family", "Yes", 456987, "Kompally", "IOB0003")

ob4 = Bank()
ob4.getdata("ABC", "Yes", 478965, "Medchal", "IOB0004")

ob5 = Bank()
ob5.getdata("XYZ", "Yes", 5698745, "Madhapur", "IOB0005")
print(ob1.acc, ob1.atm, ob1.savings, ob1.branch, ob1.ifsc)
print(ob1.id,ob1.name,ob1.bname,ob1.loc)
print(ob2.acc, ob2.atm, ob2.savings, ob2.branch, ob2.ifsc)
print(ob2.id,ob2.name,ob2.bname,ob2.loc)
print(ob3.acc, ob3.atm, ob3.savings, ob3.branch, ob3.ifsc)
print(ob3.id,ob3.name,ob3.bname,ob3.loc)
print(ob4.acc, ob4.atm, ob4.savings, ob4.branch, ob4.ifsc)
print(ob4.id,ob4.name,ob4.bname,ob4.loc)
print(ob5.acc, ob5.atm, ob5.savings, ob5.branch, ob5.ifsc)
print(ob5.id,ob5.name,ob5.bname,ob5.loc)

"""
"""
class Bank:
    bname = "SBI"
    branch = "Hyderabad"
    ifsc = "SBIN000123"
    helpline = "1800-11-2211"
    #Constructor to initialize object members
    def __init__(self, name, age, phone, pan, balance):
        self.name = name
        self.age = age
        self.phone = phone
        self.pan = pan
        self.balance = balance
c1 = Bank("Aditya", 22, 9876543210, "ABVCGDHJD", 50000)
c2 = Bank("Adil", 23, 468214, "bsubcjca",568471 )
c3 = Bank("Rahul", 24, 5988745,"hbxksbxjhc",45035 )
c4 = Bank("aman", 25, 59858745,"hbxksbhhxjhc",4541035 )
c5 = Bank("Rahul", 30, 598814745,"hbxkosbxjhc",4503665 )

print(c1.name,c1.phone,c1.balance)
"""


"""
import logging
logging.basicConfig(
    filename="Bank.log"
    level = logging.INFO,
    format="%(asctime)s - %(levelname)s -%(message)s"
)
"""
"""
class Bank:
    bname = "SBI"
    branch = "Hyderabad"
    ifsc = "SBIN000123"
    helpline = "1800-11-2211"
    #Constructor to initialize object members
    def __init__(self, name, age, phone, pan, balance):
        self.name = name
        self.age = age
        self.phone = phone
        self.pan = pan
        self.balance = balance
#Object method
    def display(self):
        print(self.name, self.phone, self.balance)
    def change_phone(self, new_phone):
        self.phone = new_phone
#withdraw money
    def withdraw(self, amount):
            if self.balance <= 0:
                print("Invalid amount!")
            
            elif(self.balance > 0):
                self.balance -= amount
                print(f" New Balance: {self.balance}")

#object creation
obj1 = Bank("Aditya", 22, 9876543210, "ABVCGDHJD", 50000)

obj1.display()
obj1.withdraw(2000)
obj1.display()
obj1.change_phone("99999999")
obj1.display()
"""

import logging
logging.basicConfig(
    filename="Result.log",
    level = logging.INFO,
    format="%(asctime)s - %(levelname)s -%(message)s"
)
class Result10th:
    def __init__(self,name,phone_no,email,passing_year,class_name):
        self.name = name
        self.phone_no = phone_no
        self.email = email
        self.passing_year = passing_year
        self.class_name = class_name
    def display(self):
        logging.info("Name: %s",self.name)
        logging.info("phone_no: %s",self.phone_no)
        logging.info("email: %s", self.email)
        logging.info("passing_year: %s", self.passing_year)
        logging.info("class_name: %s", self.class_name)
class Result12th(Result10th):
    def __init__(self,name,phone_no,email,passing_year,class_name,passing_year12th,percentage12th):
        super().__init__(name,phone_no,email,passing_year,class_name)
        self.passing_year12th = passing_year12th
        self.percentage12th  = percentage12th
    def display(self):
        super().display()
        logging.info("passing_year12th: %s", self.passing_year12th)
        logging.info("percentage12th: %s", self.percentage12th)
class ResultBE(Result12th):
    def __init__(self,name,phone_no,email,passing_year,class_name,passing_year12th,percentage12th,branch,university,bE_percentage):
        super().__init__(name,phone_no,email,passing_year,class_name,passing_year12th,percentage12th)
        self.branch = branch
        self.university = university
        self.bE_percentage = bE_percentage
    def display(self):
        super().display()
        logging.info("branch: %s",self.branch)
        logging.info("university: %s",self.university)
        logging.info("bE_percentage: %s",self.bE_percentage)
Result_student1 = ResultBE("Meenakshi",852741698,"meenakshireddy,123@gmail.com",2026,"Training",2022,97,"IT","JNTU",85)
Result_student1.display()
