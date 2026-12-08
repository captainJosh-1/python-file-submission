print("[CHETAN RAJPUT, V sem]")
print("Enrollment No.- 0863CS241056")

list = [10,20,30,40,50,60]

k = int(input('Enter k rotate:'))
k = k % len(list)
print(list)
list1 = list[-k:] + list[:-k]

print(list1)