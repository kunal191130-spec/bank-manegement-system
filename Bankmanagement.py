class Account():
    
    def __init__(self, holdername, bal, acc):
        self.name = holdername
        self.balance = bal
        self.account_no = acc

    #debit method
    def debit(self, amount):
         
        if amount > self.balance:
            print("You have not enough amount")
        else:
            self.balance -= amount
            self.save_balance()
            self.save_history(
                f"{self.name} Debited as {amount} ||  Total Balance = {self.balance}"
            )
            print("Rs", amount , "debit")
            print("total bal: ", self.balance)

    #credit metod
    def credit(self, amount):
        self.balance += amount
        self.save_balance()
        self.save_history(
                f"{self.name}  credit as {amount} ||  Total Balance = {self.balance}"
        )
        print("Rs", amount , "credit")
        print("tatal bal: ", self.balance)

    def save_history(self, text):
        with open("Bank Project\\Tranjection.txt", "a") as f:
            f.write(text + "\n")

    def save_balance(self):
        with open("Bank Project\\Tranjection.txt", "w") as f:
            f.write(str(self.balance))

try:
    
    with open("balance.txt", "r") as f:
        balance = float(f.read())

except FileNotFoundError:

    balance = 10000
    

a1 = Account("kunal", balance , 7505871072)

while True:

    try: 
        print("d = debit")
        print("c = creadit")
        print("b = close program ")
        choice = (input("Enter choice: "))
        
        if choice == "d":
            a1.debit(int(input("Enter debit ammount: ")))
            

        elif choice == "c":
            a1.credit(int(input("Enter credit ammount: ")))

        elif choice == "b":
            print("Program closed ")
            break

        else:
            print("Invailid choice")

        

    except ValueError:

        print("invellid intger")
    