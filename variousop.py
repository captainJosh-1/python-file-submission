print("[CHETAN RAJPUT, V sem]")
print("Enrollment No.- 0863CS241056")

class Me:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return (f'Name : {self.name} and age : {self.age}')


n1 = Me('CHETAN RAJPUT', 20)
print(n1)