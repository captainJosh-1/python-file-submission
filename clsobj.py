print("[CHETAN RAJPUT, V sem]")
print("Enrollment No.- 0863CS241056")

class Student:

    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.marks = marks

    def has_passed(self):
        return self.marks >= 33

    def __str__(self):
        status = "pass" if self.has_passed() else "fail"
        return f'name :{self.name}roll : {self.roll} marks:{self.marks} status:{status}'


n1 = Student('Aman ', 27, 32)
n2 = Student('CHETAN',20,70)

print(n1)
print(n2)