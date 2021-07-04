from math import *

def pi(p: int) -> float:
    n = 6
    p1 = 6
    p2 = 4*sqrt(3)
    a = p1/2
    b = p2/2
    while (b-a)>10**(-p):
        n += 1
        a = n*sin(radians(180/n))
        b = n*tan(radians(180/n))
    a = round(a, p)
    return a

def defnumber() -> int:
    try:
        number = int(input("A number : "))
        if number <= 0:
            raise ValueError
    except ValueError:
        return defnumber()
    return number

if __name__ == "__main__":
    print(pi(defnumber()))