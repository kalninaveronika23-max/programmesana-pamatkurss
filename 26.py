"""
Autors: Veronika Kalniņa
Datums: 02.12.26
Mērķis: Skaitļu dueļa spēle, kas aprēķina varoņa iegūtos punktus.
"""
vards = input("Ievadi varoņa vārdu: ")
speks = int(input("Uzbrukuma spēks: "))
veiksme = float(input("Veiksmes koeficients(piem., 1.2): "))

#Aprēķina kopējos dueļa punktus, ņemot vērā spēku, veiksmi un sākuma bonusu. 
rezultats = (speks ** 2) * veiksme + 10
print(f"{vards} duelī iegūst {rezultats:.1f} punktus!")")