print("[CHETAN RAJPUT, V sem]")
print("Enrollment No.- 0863CS241056")

for i in range(1,4):
    for j in range(1,4):
        if i==j or i>j:
            print('*', end=' ')
    print()

for i in range(1,4):
    for j in range(1,4):
        if i==j or i<j:
            print('*', end=' ')
    print()