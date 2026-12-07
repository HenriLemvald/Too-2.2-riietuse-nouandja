nimi = input("Sisesta oma nimi: ").strip()
if not nimi.isalpha():  # lisasin puuduva kooloni
    print("Nimi peab olema ainult tähtedest!")
    nimi = "sõber"
nimi = nimi.capitalize()  # salvestan tulemuse muutujasse

try:
    temp = float(input("Mitu kraadi on õues? "))  # int -> float, et ka 2.5 sobiks
except ValueError:
    print("Temperatuur peab olema arv! Võtan 0 kraadi.")
    temp = 0

vihm = input("Kas sajab vihma? (jah/ei) ").strip().lower()  # .lower(), et "JAH" ka toimiks

if temp < -10:  # kõige külmem tingimus esimeseks
    riided = "talvejope, müts ja kindad"
elif temp < 5:
    riided = "soe jope ja müts"
elif temp < 15:  # "else if" -> "elif"
    riided = "kerge jope"
else:
    riided = "T-särk"

if vihm == "jah":  # "=" -> "=="
    riided += " ja vihmavari"  # "=" -> "+=", et lisada juurde

print(f"{nimi}, õues on {temp} kraadi. Pane selga: {riided}.")  # lisasin f-tähe

if temp >= 25 and vihm != "jah":  # "or" -> "and"
    print("Ära unusta päikesekreemi!")
elif temp <= -20:
    print("Väga külm! Mõtle, kas pead üldse välja minema.")