
def defnumber() -> int:
    try:
        number = int(input("A number : "))
        if number <= 0:
            raise ValueError
    except ValueError:
        return defnumber()
    return number

def sqrt(N: int) ->  float:
    R = 1
    for i in range(10000):
        R = (1/2)*(R+N/R)
    return R

if __name__ == "__main__":
    number = defnumber()
    print(f"√{number} ≈ {sqrt(number)}")
