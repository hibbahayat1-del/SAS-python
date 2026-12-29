nombre1 = int(input("enter Premier nombre :"))
nombre2 = int(input("Deuxième nombre :"))

if nombre1 == 0 or nombre2 == 0:
  print("produit nul")
elif (nombre1 <0 and  nombre2>0) or (nombre1>0 and nombre2<0):
  print("Produit négatif")
else:
  print("Produit positif")








