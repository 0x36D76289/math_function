
def sqrt(n:int) -> float:
    """
    Returns the square root of n.
    """
    x = n
    y = 1
    while x > y:
        x = (x + y) // 2
        y = n // x
    return x

def main():
    # Demande à l'utisateur entrer un nombre
    n = int(input("Entrez un nombre: "))
    # Affiche le résultat
    print("La racine carré de", n, "est", sqrt(n))

if __name__ == '__main__':
    main()