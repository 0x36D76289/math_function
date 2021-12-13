
def calcul_pi(n:int) -> float:
    """ n est le nombre de termes de la série de pi
        -> float
    Calcul de pi par la formule de Leibniz
    """
    pi = 0
    for k in range(n):
        pi += (-1)**k / (2*k + 1)
    return pi * 4

def main():
    # demande à l'utilisateur d'entrer un nombre
    n = int(input("Entrez un nombre entier positif : "))
    # affiche le résultat
    print("Le nombre de termes de la série de pi est :", calcul_pi(n))

if __name__ == "__main__":
    main()
