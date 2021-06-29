
def defnumber() -> int:
    try:
        number = int(input("A number : "))
        if number < 0:
            raise ValueError
    except ValueError:
        return defnumber()
    return number

def defpower() -> int:
    try:
        power = int(input("A power : "))
        if power < 0:
            raise ValueError
    except ValueError:
        return defpower()
    return power

def power(number: int, power: int) -> int:
    if power == 0:
        return 1
    result = 1  
    for i in range(power):
        result *= number
    return result

if __name__ == "__main__":
    number = defnumber()
    powers = defpower()
    print(f"{number}**{powers}\t = {power(number, powers)}")
