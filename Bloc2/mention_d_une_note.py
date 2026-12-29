note = float(input("Note sur 20 : "))
if  20>=note >=16 :
   print("Très bien")
elif  16>note >= 14:
   print("Bien")
elif 14>note >=12:
   print("Assez bien")
elif 12>note>=10:
   print("Passable")
elif 0<=note<10 :
   print("Non admis")
else :
   print("Note invalide")