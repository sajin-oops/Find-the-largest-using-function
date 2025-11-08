def find_largest(a,b,c):
    if a >b and a>c:
        print(f"{a} is greater than {b} and {c}")
    elif b > a and b > c:
        print(f"{b} is greater than {a} and {c} ")
    else:
        print(f"{c} is greater")

find_largest(2,42,23)

'''
O/P

42 is greater than 2 and 23 

'''