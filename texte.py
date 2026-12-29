
print("===== ANALYSE DE TEXTE =====")

texte = input("Entrez un mot ou une phrase : ")

# Calcul de la longueur
longueur = len(texte)

# Conversion en majuscules
majuscules = texte.upper()

# Conversion en minuscules
minuscules = texte.lower()

# Inversion du texte
inverse = texte[::-1]

print("\n===== RESULTATS =====")

print(f"Texte original : {texte}")
print(f"Longueur : {longueur} caractères")
print(f"En majuscules : {majuscules}")
print(f"En minuscules : {minuscules}")
print(f"Texte inversé : {inverse}")

# Vérification du palindrome
# On supprime les espaces et on ignore les majuscules/minuscules

texte_nettoye = texte.replace(" ", "").lower()

if texte_nettoye == texte_nettoye[::-1]:
    print("Résultat : C'est un palindrome !")
else:
    print("Résultat : Ce n'est pas un palindrome.")

# Vérification de la chaîne originale
print(f"\nTexte original conservé : {texte}")

print("===== FIN DU PROGRAMME =====")
