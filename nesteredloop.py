print("[CHETAN RAJPUT, V sem]")
print("Enrollment No.- 0863CS241056")

r = int(input('Enter rows :'))
c = int(input('Enter column :'))

for i in range(r):
    for j in range(c):
        if i == j or j == 0 or i == r-1:
            print('*', end=' ')
        else:
            print(' ', end=" ")
    print()