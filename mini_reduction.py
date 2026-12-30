
print("===== CALCUL DE REDUCTION DE PRIX =====")

# Saisie du prix initial
try:
    prix_initial = float(input("Prix du produit (€) : "))

    if prix_initial <= 0:
        print("Erreur : le prix doit être supérieur à 0.")
        exit()

except ValueError:
    print("Erreur : veuillez entrer un prix valide.")
    exit()

# Informations du client
statut = input("Êtes-vous étudiant ? (o/n) : ").strip().lower()

if statut not in ["o", "n"]:
    print("Erreur : réponse invalide.")
    exit()

try:
    fidelite = int(input("Fidélité (en années) : "))

    if fidelite < 0:
        print("Erreur : la fidélité ne peut pas être négative.")
        exit()

except ValueError:
    print("Erreur : veuillez entrer un nombre entier.")
    exit()

# Calcul des réductions
reduction = 0.0

# Réduction étudiant : 10 %
if statut == "o":
    reduction_etudiant = prix_initial * 0.10
    reduction += reduction_etudiant
else:
    reduction_etudiant = 0

# Réduction fidélité : 15 %
if fidelite >= 5:
    reduction_fidelite = prix_initial * 0.15
    reduction += reduction_fidelite
else:
    reduction_fidelite = 0

# Réduction supplémentaire de 5 €
if prix_initial > 100:
    reduction_supplementaire = 5.0
    reduction += reduction_supplementaire
else:
    reduction_supplementaire = 0

# Calcul du prix final
prix_final = prix_initial - reduction

# Empêcher un prix négatif
if prix_final < 0:
    prix_final = 0.0
    reduction = prix_initial

# Affichage des résultats
print("\n===== RESULTAT =====")

print(f"Prix initial : {prix_initial:.2f} €")
print(f"Réduction étudiant : {reduction_etudiant:.2f} €")
print(f"Réduction fidélité : {reduction_fidelite:.2f} €")
print(f"Réduction supplémentaire : {reduction_supplementaire:.2f} €")
print(f"Réduction totale : {reduction:.2f} €")
print(f"Prix final : {prix_final:.2f} €")

print("==============================")
