from math import *

def pi(N: int) -> float:
    n = 6
    a = 3
    b = (4*sqrt(3))/2
    while (b-a)>10**(-N):
        n += 1
        a = n*sin(radians(180/n))
        b = n*tan(radians(180/n))
    a = round(a, N)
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
    number = defnumber()
    print(f"π ≈ {pi(number)}")