N = float(input("entrer un nombre :"))
r = N%2
if r == 0 :
  print("Nomber et pair")
else :
  print("Nomber et impair")

note = float(input("entrer un nombre :"))
if note >= 10:
 print("passable")
elif note >= 14:
 print("bien")
else:
 print("nom admis")


note = 16
print( note >=0 and note <= 20)
print(note <0 or note >20)

