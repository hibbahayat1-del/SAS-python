
prix=int(input("ecrire le prix ou compteur :"))
heure=int(input("ecrire l'heure :"))
if prix < 0 or heure <0 or heure > 23 :
 print("erreur")
elif heure >=20 or heure< 6:
  r= prix * 1.5
  print(f"À payer {r:.2f}")
else :
   print(f"À payer {prix:.2f} DH")