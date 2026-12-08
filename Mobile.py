print("[CHETAN RAJPUT, V sem]")
print("Enrollment No.- 0863CS241056")

class Battery:

    def __init__(self,mah,level=100):
        self.mah=mah
        self.level=level

    def check(self):
        if self.level <=20:
            return 'Low Battery! Replace'
        return 'FINE'

    def __str__(self):
        return f'Battery: {self.mah} | Level: {self.level}'

class Mobile:
    def __init__(self,model,mah=5000):
        self.model=model
        #object
        self.mah= Battery(mah)             #with this object we can access everything from the battery class
        self.mah.check()

    def boost(self,b=10):
        self.mah.level = self.mah.level + b
        if self.mah.level >=100:
            self.mah.level = 100

    def drain(self,drain=10):
        self.mah.level = self.mah.level - drain
        if self.mah.level <=0:
            self.mah.level = 20

    def __str__(self):
        return f'Model : {self.model} | Battery : {self.mah}'

m1=Mobile('IPhone 15',3540)
print(m1,' | ',m1.mah.check())
m1.drain(50)
print(m1,' | ',m1.mah.check())