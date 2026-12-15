duree = int(input("Entrée une durée en seconde : "))
heure = duree // 3600
minute = (duree % 3600) // 60
seconde = duree % 60
print (f"Cela donne {heure}h {minute}min {seconde}s")