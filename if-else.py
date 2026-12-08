print("[CHETAN RAJPUT, V sem]")
print("Enrollment No.- 0863CS241056")


age = int(input('Enter your age: '))

if age >= 18:
    print('You can vote')
    
    if age > 55:
        print('Senior citizen')
    else:
        print('Youth citizen')

elif age < 18 and age >= 0:
    print('You cannot vote')

else:
    print('Invalid age')