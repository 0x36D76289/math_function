
def float_power(base:float, exponent: float) -> float:
    """ base: valeur de la base, exponent: valeur de l'exposant
        -> float
    calcul la valeur de la base au carré
    """
    if exponent == 0:
        return 1
    else:
        return base * float_power(base, exponent - 1)

def main():
    # demande à l'utilistaeur de saisir la base et l'exposant
    base = float(input("base: "))
    exponent = float(input("exposant: "))

    # affiche le résultat
    print(float_power(base, exponent))

if __name__ == "__main__":
    main()