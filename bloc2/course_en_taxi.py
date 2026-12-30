
prix = float(input("Prix au compteur : "))
heure = int(input("Heure (0 a 23) : "))

if prix < 0:
    print("Erreur prix")

elif heure < 0 or heure > 23:
    print("Erreur heure")

else:
    if heure >= 20 or heure < 6:
        prix_final = prix * 1.5
    else:
        prix_final = prix

    print(f"A payer : {prix_final:.2f} DH")
    
