
print("===== MINI-CALCULATRICE =====")

try:
    nombre1 = float(input("Entrez le premier nombre : "))
    nombre2 = float(input("Entrez le deuxième nombre : "))

    print("\nChoisissez une opération :")
    print("1. Addition (+)")
    print("2. Soustraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    choix = input("Votre choix : ")

    if choix == "1" or choix == "+":
        resultat = nombre1 + nombre2
        print(f"Résultat : {nombre1} + {nombre2} = {resultat}")

    elif choix == "2" or choix == "-":
        resultat = nombre1 - nombre2
        print(f"Résultat : {nombre1} - {nombre2} = {resultat}")

    elif choix == "3" or choix == "*":
        resultat = nombre1 * nombre2
        print(f"Résultat : {nombre1} * {nombre2} = {resultat}")

    elif choix == "4" or choix == "/":
        if nombre2 != 0:
            resultat = nombre1 / nombre2
            print(f"Résultat : {nombre1} / {nombre2} = {resultat}")
        else:
            print("Erreur : division par zéro impossible.")

    else:
        print("Erreur : opération invalide.")

except ValueError:
    print("Erreur : veuillez saisir des nombres valides.")

print("===== FIN DU PROGRAMME =====")
