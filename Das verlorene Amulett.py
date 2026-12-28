print("Willkommen bei Das verlorene Amulett!")

name = input("Wie heißt du, Abenteurer? ")

print("Hallo " + name + "!")
print("Du befindest dich im geheimnisvollen Elbenwald.")
print("Deine Großmutter hat dir ein besonderes Amulett geschenkt.")
print("Doch Diebe haben es gestohlen und seine Teile im Elbenwald verstreut.")
print("Du musst das Amulett wiederfinden!")

amuletteil = False

weg = input("Möchtest du in den Wald oder in die Höhle gehen? ")

if weg == "Wald":
    print("Du betrittst den Wald.")
    print("Zwischen den Bäumen, die wie große Riesen wirken, siehst du ein altes Camp.")

else:
    print("Du betrittst die Höhle.")
    print("An den Wänden entdeckst du geheimnisvolle Zeichnungen.")
    print("Du findest ein Stück des Amuletts!")
    amuletteil = True

if amuletteil == True:
    print("Du besitzt jetzt ein Stück des Amuletts!")

else:
    print("Du hast noch kein Stück des Amuletts gefunden.")
