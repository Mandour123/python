
print("===== CONVERSION DE TEMPERATURES =====")

print("1. Celsius vers Fahrenheit et Kelvin")
print("2. Fahrenheit vers Celsius et Kelvin")

choix = input("Choisissez le sens de conversion : ")

try:
    if choix == "1":
        c = float(input("Entrez la température en Celsius : "))

        f = c * 9 / 5 + 32
        k = c + 273.15

        print("\n===== RESULTATS =====")
        print(f"{c}°C = {f}°F")
        print(f"{c}°C = {k}K")

    elif choix == "2":
        f = float(input("Entrez la température en Fahrenheit : "))

        c = (f - 32) * 5 / 9
        k = c + 273.15

        print("\n===== RESULTATS =====")
        print(f"{f}°F = {c}°C")
        print(f"{f}°F = {k}K")

    else:
        print("Erreur : choix invalide.")

except ValueError:
    print("Erreur : veuillez entrer une valeur numérique.")

print("===== FIN DU PROGRAMME =====")
