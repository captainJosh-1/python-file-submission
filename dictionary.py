print("[CHETAN RAJPUT, V sem]")
print("Enrollment No.- 0863CS241056")

faculty = {
    'name':['Avijeet Vyas','Ashu Vyas'],
    'dept':['CSE','MBA'],
    'age':[34,33],
    'salary':[48000,50000]
}

print(faculty)
print(len(faculty))

print(faculty['dept'])
faculty['dept'] = 'ECE'

for a in faculty.keys():
    print(a)

for a in faculty.values():
    print(a)

for a,b in faculty.items():
    print(f'{a} is {b}')