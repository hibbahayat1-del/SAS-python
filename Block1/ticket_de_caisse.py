Article = input("article :")
Prix = float(input("Prix :"))
Quantite =int(input("quantite :"))
remise=float(input("Remise en % :")) 

print(f"{Quantite} x {Article}")
T = Prix * Quantite
Rm = T* remise/100
p = T - Rm
print(f"T,{T:.2f} DH")
print(f"Rm,{Rm:.2f} DH")
print(f"p,{p:.2f} DH")