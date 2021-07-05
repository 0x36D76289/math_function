
def absolute(N: int) -> int:
    if N < 0:
        return -N
    return N

def defnumber() -> int:
    try:
        number = int(input("A number : "))
    except ValueError:
        return defnumber()
    return number

if __name__ == "__main__":
    number = defnumber()
    print(f"|{number}| = {absolute(number)}")
