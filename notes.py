
print("===== GESTION DES NOTES DES ETUDIANTS =====")

# Seuil de réussite
seuil = 10

# Liste pour stocker les notes
notes = []

# Saisie des notes
while True:
    entree = input("Entrez une note ou 'stop' pour terminer : ").strip()

    if entree.lower() == "stop":
        break

    try:
        note = float(entree)

        if note < 0 or note > 20:
            print("Erreur : la note doit être entre 0 et 20.")
        else:
            notes.append(note)
            print("Note ajoutée avec succès.")

    except ValueError:
        print("Valeur incorrecte, merci d'entrer un nombre.")

# Affichage des résultats
print("\n===== RESULTATS DES ETUDIANTS =====")

if len(notes) == 0:
    print("Aucune note enregistrée.")

else:
    for index, note in enumerate(notes, start=1):

        if note >= seuil:
            statut = "Admis"
        else:
            statut = "Refusé"

        print(f"Étudiant {index} : note {note} → {statut}")

# Calcul de la moyenne
if len(notes) > 0:
    moyenne = sum(notes) / len(notes)
    print(f"\nMoyenne générale : {moyenne:.2f}/20")

print("===== FIN DU PROGRAMME =====")
