print("[CHETAN RAJPUT, V sem]")
print("Enrollment No.- 0863CS241056")

def add(a,b):
    t = a+b
    m = a*b
    return t,m


sum = lambda a,b : a+b
print(sum(10,20))

sq = lambda n : n*n
print(sq(23))

greater = lambda a,b : a if a>b else b
print(greater(10,2))

l1 = [5,6,7,8,9]
result = list(map(lambda n : n*n, l1))
print(result)

even = list(filter(lambda n : n%2 == 0, l1))
print(even)