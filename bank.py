print('CHETAN RAJPUT')
print('0863CS241056')

class Bank:
    def __init__(self,name,acc_no,bal=1000):
        self.name= name
        self.acc_no = acc_no
        self.__bal = bal
        self.trans = []

    def display(self):
        print('-'*30)
        print('BOB')
        print('-'*30)
        print(f'Holder Name : {self.name}')
        print(f'Account No : {self.acc_no}')
        print(f'Balance : Rs{self.__bal}')
        print('-'*30)

    def credit(self,cr_amt):
        self.bal = self.__bal + cr_amt
        print(f'Hey {self.name} amount credited Rs{cr_amt}')
        print(f'Total Balance Rs {self.__bal} ')
        self.trans.append(['cr',cr_amt])

    def debit(self,db_amt):
        if self.bal < db_amt:
            print('Insufficient Balance')
        else:
            self.bal = self.__bal - db_amt
            print(f'Hey {self.name} amount debited Rs{db_amt}')
            print(f'Total Balance Rs {self.__bal} ')
            self.trans.append(['db',db_amt])

    def passbook(self):
        print('-'*30)
        print('BOB')
        print('-'*30)
        print('S.No       Cr/Db           Amount')
        print('-'*30)
        i=1
        for a,b in self.trans:
            print(f'{i}          {a}             Rs {b}')
            i+=1
        print('-'*30)
        print(f'Total Balance Rs{self.bal}')
        print('-'*30)

    def acc_type(self):
        print("Normal Bank Account")

class Saving(Bank):
    def __init__(self,name,acc_no,bal=2000,rate=1.5):
        super().__init__(name,acc_no,bal)
        self.rate=rate

    def add_interest(self):
        self.int=self.bal * self.rate
        self.bal=self.bal * self.int
        print(f'Interest added Rs{self.int}')
        print(f'Toal Balance is Rs{self.bal}')
        self.trans.append([self.int,'int'])

    def acc_type(self):
        print("Saving Bank Account")

class Joint(Saving, Bank):
    def __init__(self, name1, name2, acc_no, bal=2000, rate=1.5):
        super().__init__(name1, acc_no, bal, rate)
        self.name1 = name1
        self.name2 = name2

    def bank_info(self):
        print(f'First Account Holder : {self.name1}')
        print(f'Second Account Holder : {self.name2}')

    def acc_type(self):
        print("Joint Bank Account")
        print('-'*30)


b1 = Bank('CHETAN RAJPUT',1001,10000)
b1.display()
b1.credit(2500)
b1.debit(200)
b1.passbook()
b1.acc_type()

b2=Saving('Amit Sharma',1001,50000)
b2.credit(2000)
b2.credit(3000)
b2.debit(1000)
b2.add_interest()
b2.debit(150)
b2.passbook()
b2.passbook()
b2.acc_type()

b3 = Joint('tony', 'dony', 1002, 50000)
b3.display()
b3.acc_type()