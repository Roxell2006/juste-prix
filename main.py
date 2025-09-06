import random

nombre_min = 1
nombre_max = 100
game = "start"

def demander_nombre(min=1, max=10):
    nombre = 0
    while nombre == 0:
        try:
            nombre = int(input(f"Quel est le nombre magique (entre {min} et {max}) ? "))
            if nombre < min or nombre > max:
                print(f"Veuillez entrer un nombre entre {min} et {max} s.v.p.")
                nombre = 0
        except:
            print(f"Veuillez entrer uniquement un nombre entre {min} et {max} s.v.p.")

    return nombre

while game == "start":
    juste_prix = random.randint(nombre_min, nombre_max)
    nombre_tentative = 1
    win = False

    while not win:
        print()
        print(f"Tentative: {nombre_tentative}")
        nombre = demander_nombre(nombre_min, nombre_max)
        if nombre == juste_prix:
            print("Bravo ! vous avez gagné")
            win = True
        elif nombre > juste_prix:
            print("Le juste prix est plus petit")
        else:
            print("Le juste prix est plus grand")
        nombre_tentative += 1

    reponse = ""
    while reponse not in ["o", "n"]:
        reponse = input("Voulez-vous rejouer ? (o/n)")
        if reponse == "n":
            game = "stop"
        elif reponse == "o":
            game = "start"