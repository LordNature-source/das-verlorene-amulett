print("Willkommen bei Das verlorene Amulett!")

name = input("Wie heißt du, Abenteurer? ")

print("Hallo " + name + "!")
print("Du befindest dich im geheimnisvollen Elbenwald.")
print("Deine Großmutter hat dir ein besonderes Amulett geschenkt.")
print("Doch Diebe haben es gestohlen und seine Teile im Elbenwald verstreut.")
print("Du musst das Amulett wiederfinden!")

amuletteil = False
inventar = []
weg = input("Möchtest du in den Wald oder in die Höhle gehen? ")

if weg == "Wald":
    print("Du betrittst den Wald.")
    print("Zwischen den Bäumen, die wie große Riesen wirken, siehst du ein altes Camp.")
    print("In der Mitte des Camps findest du eine geheimnisvolle Truhe.")

    print("Du öffnest die Truhe und entdeckst vier Gegenstände.")

    antwort = input("Möchtest du die leuchtende Laterne mitnehmen? (ja/nein) ")
    if antwort == "ja":
        inventar.append("Leuchtende Laterne")
        print("Du hast die Laterne eingepackt.")

    antwort = input("Möchtest du die alte Karte mitnehmen? (ja/nein) ")
    if antwort == "ja":
        inventar.append("Alte Karte")
        print("Du hast die Karte eingepackt.")

    antwort = input("Möchtest du den Rucksack mitnehmen? (ja/nein) ")
     if antwort == "ja":
        inventar.append("Rucksack")
        print("Du hast den Rucksack eingepackt.")

    antwort = input("Möchtest du die Wanderschuhe mitnehmen? (ja/nein) ")
     if antwort == "ja":
        inventar.append("Wanderschuhe")
        print("Du hast die Wanderschuhe eingepackt.")

else:
    print("Du betrittst die Höhle.")
    print("An den Wänden entdeckst du geheimnisvolle Zeichnungen.")
    print("Du findest die Anleitung des Amuletts!")
    amuletteil = True
print("Das befindet sich in deinem Inventar:")

for gegenstand in inventar:
    print("- " + gegenstand
if amuletteil == True:
    print("Du besitzt jetzt ein Stück des Amuletts!")

else:
    print("Du hast noch kein Stück des Amuletts gefunden.")
