a = int(input("Premier nombre : "))
b = int(input("Deuxième nombre : "))

if a == 0 or b == 0:
    print("Produit nul")

elif a < 0 and b > 0:
    print("Produit négatif")

elif a > 0 and b < 0:
    print("Produit négatif")

elif a < 0 and b < 0:
    print("Produit positif")

elif a > 0 and b > 0:
    print("Produit positif")