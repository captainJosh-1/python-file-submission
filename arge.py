print("[CHETAN RAJPUT, V sem]")
print("Enrollment No.- 0863CS241056")

def add(*values, sign=1):
    sum = 0
    for a in values:
        sum = sum + a
    return sum * sign

print(add(10,20,30,40,50,60,70,sign=-1))


def error_log(first, *args):
    print(f'[{first}]', *args)

error_log('Info', 'User login', 'Wrong IP')
error_log('Error', 'No database found', 'Check records')