def absolut(x:int) -> int:
    if x < 0:
        return -x
    return x

def main():
    # demande à l'utilisateur d'entrer un nombre
    x = int(input("Entrez un nombre: "))
    # affiche le résultat de la fonction absolut
    print(absolut(x))

if __name__ == '__main__':
    main()