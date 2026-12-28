article = input("Article : ")
prix = float(input("Prix : "))
quantite = int(input("Quantite : "))
remise = float(input("Remise en % : "))

total = prix * quantite
montant_remise = total * remise / 100
a_payer = total - montant_remise

print(f"{quantite} x {article}")
print(f"Total   : {total:.2f} DH")
print(f"Remise  : {montant_remise:.2f} DH")
print(f"À payer : {a_payer:.2f} DH")