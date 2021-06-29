
def defnumber() -> int:
    try:
        number = int(input("A number : "))
        if number < 0:
            raise ValueError
    except ValueError:
        return defnumber()
    return number

def factorial(number: int) -> int:
    result = 1
    for i in range(1, number):
        result *= i+1
    return result

if __name__ == "__main__":
    number = defnumber()
    print(f"{number}! = {factorial(number)}")