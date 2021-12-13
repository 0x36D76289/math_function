
def factorial_rec(number: int) -> int:
    """ number: eniter à calculer
        -> entier
    calcul de la factorielle de number
    """
    if number == 0:
        return 1
    return number * factorial_rec(number-1)

def main():
    # demande à l'utilisateur d'entrer un nombre
    number = int(input("Entrez un nombre: "))
    # affiche le résultat
    print(factorial_rec(number))

if __name__ == "__main__":
    main()