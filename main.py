import random

while True:

    # Start

    print()
    print(" ⚙️ ⚙️ ⚙️  Die Schrumf- und Vergrößerungsmaschine ⚙️ ⚙️ ⚙️ ")
    print()
    print("Ich sitze in meinem Kinderzimmer und baue mit fischertechnik. Letzte Woche hatte ich eine verrückte Idee:")
    print("Eine Maschine, die Gegenstände schrumpfen und vergrößern kann. Seit Tagen arbeite ich daran. Schraube für Schraube, Zahnrad für Zahnrad.")
    print("Heute ist es endlich so weit. Die Maschine ist fertig. Vorsichtig schließe ich die Batterie an. Mein Herz klopft schneller. Jetzt kommt der erste Test.")
    print("Ich drücke den Knopf ... Nichts. Dann plötzlich ...")
    print("Ein seltsames Kribbeln durchströmt meinen ganzen Körper. Das Kribbeln wird stärker und stärker und dann ist es plötzlich vorbei. Verwirrt schaue ich mich um. Irgendetwas stimmt nicht.")
    print("Mein Schreibtisch wirkt riesig. Das Bett sieht aus wie ein Berg. Selbst die Bücher in meinem Regal ragen wie Hochhäuser über mir.")
    print("Da wird mir klar, was passiert ist: Die Maschine funktioniert!")
    print("Aber anstatt einen Gegenstand zu schrumpfen, habe ich mich selbst geschrumpft. Einen Moment lang freue ich mich. Meine Erfindung funktioniert tatsächlich.")
    print("Doch die Freude hält nicht lange an. Wie soll ich jetzt wieder normal groß werden? Schnell laufe ich zur Maschine zurück und drücke erneut den Knopf. Nichts passiert.")
    print("Die Batterie ist leer. Ohne eine neue Batterie kann ich die Maschine nicht benutzen. Irgendwo in meinem Zimmer muss noch eine Batterie liegen. Ich weiß, dass ich eine habe.")
    print("Ich muss sie nur finden. Also fasse ich meinen Mut zusammen und mache mich auf den Weg.")
    print("Mein Abenteuer beginnt jetzt.")
    print()

    name = input("Mein Name ist:")

    while True:
        print()
        print("Wähle einen Schwierigkeitsgrad:")
        print("1 = Leicht")
        print("2 = Mittel")
        print("3 = Schwer")

        schwierigkeitsgrad = input("Deine Wahl: ")

        if schwierigkeitsgrad == "1":
            mut = 60
            break

        elif schwierigkeitsgrad == "2":
            mut = 50
            break

        elif schwierigkeitsgrad == "3":
            mut = 35
            break

        else:
            print("❌Bitte 1, 2 oder 3 eingeben.❌")

    start_mut = mut
    max_mut = mut

    # Position der Maschine festlegen
    maschine_x = 0
    maschine_y = 0

    # Startposition
    position_x = maschine_x
    position_y = maschine_y

    # Position der Möbel festegen

    bett = [
        (-10, 10), (-9, 10), (-8, 10),
        (-10, 9), (-9, 9), (-8, 9),
        (-10, 8), (-9, 8), (-8, 8),
        (-10, 7), (-9, 7), (-8, 7),
        (-10, 6), (-9, 6), (-8, 6),
        (-10, 5), (-9, 5), (-8, 5),
        (-10, 4), (-9, 4), (-8, 4),
    ]

    schrank = [
        (-10, -4), (-9, -4), (-8, -4), (-7, -4), (-6, -4), (-5, -4), (-4, -4), (-3, -4), (-2, -4),
        (-10, -5), (-9, -5), (-8, -5), (-7, -5), (-6, -5), (-5, -5), (-4, -5), (-3, -5), (-2, -5),
        (-10, -6), (-9, -6), (-8, -6), (-7, -6), (-6, -6), (-5, -6), (-4, -6), (-3, -6), (-2, -6),
    ]

    regal = [
        (6, 3), (6, 4), (6, 5), (6, 6), (6, 7), (6, 8), (6, 9), (6, 10),
        (5, 3), (5, 4), (5, 5), (5, 6), (5, 7), (5, 8), (5, 9), (5, 10),
    ]

    # Position der Batterie festlegen

    while True:
        batterie_x = random.choice(list(range(-10, -4)) + list(range(5, 11)))
        batterie_y = random.choice(list(range(-10, -4)) + list(range(5, 11)))

        position_batterie = (batterie_x, batterie_y)

        if (
            position_batterie not in bett
            and position_batterie not in schrank
            and position_batterie not in regal
        ):
            break

    batterie_gefunden = False
    schritte = 0

    ereignisse = []

    # Position der 15 zufälligen Kekskrümel festlegen

    kekskruemel = []

    while len(kekskruemel) < 15:
        x = random.randint(-10, 10)
        y = random.randint(-10, 10)

        position_kekskruemel = (x, y)

        if (
            position_kekskruemel != (0, 0)
            and position_kekskruemel not in bett
            and position_kekskruemel not in schrank
            and position_kekskruemel not in regal
            and position_kekskruemel not in kekskruemel
        ):
            kekskruemel.append(position_kekskruemel)

    print()
    print("Ziel: Finde die Batterie🔋 und bringe sie zurück zur Maschine⚙️.")
    print("Die Maschine⚙️  steht bei (0, 0).")
    print()

    spiel_aktiv = True

    while spiel_aktiv:

        schritte += 1

        print("----------------------")
        print("Schritt👣:", schritte)
        print("Position📍:", (position_x, position_y))
        print("Mut🙂:", mut)

        if batterie_gefunden:
            print("Du trägst die Batterie🔋.")
        else:
            print("Du hast die Batterie🔋 noch nicht gefunden.")

        richtung = input("In welche Richtung willst du gehen? (W/A/S/D): ").lower()
        print()

        # Testbefehle festegen

        if richtung == "/aufgeben":
            mut = 0

        elif richtung == "/batterie":
            batterie_gefunden = True
            print("TEST: Batterie🔋 erhalten.")
            continue

        elif richtung == "/position":
            print("TEST: Die Batterie🔋 befindet sich auf der Position", (batterie_x, batterie_y))
            continue

        if richtung == "/mut":
            mut = max_mut
            print("TEST: Mut🙂 wurde vollständig aufgefüllt.")
            continue
        
        if richtung == "/hilfe":
            print("Verfügbare Befehle:")
            print("W A S D = Bewegen")
            print("/aufgeben = Beendet das Spiel sofort")
            print("/position = Zeigt die aktuelle Position der Batterie🔋 an")
            print("/mut = Erhöht den Mut🙂 auf Startwert")

        # Zufallsereignisse festlegen

        zufall = random.randint(1, 100)

        if zufall <= 5:
            print()
            print("Durch das offene Fenster kommt Regen🌧️ herein!")
            print("Ich höre ein leises Prasseln. Als ich nach oben schaue, fällt ein Regentropfen vom Fensterbrett. Normalerweise würde ich ihn kaum bemerken,")
            print("doch jetzt ist der Tropfen fast so groß wie mein Kopf. Immer mehr Tropfen fallen ins Zimmer. Ich suche schnell Schutz vor dem kleinen Regenschauer.")
            print("Zum Glück finde ich ein trockenes Versteck.")
            print()
            print("Mut -3")
            mut -= 3
            ereignisse.append("Regen🌧️")

        elif zufall <= 10:
            print()
            print("Unsere Katze🐱 kommt ins Zimmer!")
            print("Plötzlich höre ich ein lautes Miauen. Der Boden beginnt leicht zu beben. Erschrocken drehe ich mich um. Vor mir steht unsere Katze.")
            print("Normalerweise ist sie klein und niedlich, doch jetzt wirkt sie riesig. Ihre Pfoten sind größer als ich. Ihre Schnurrhaare sehen aus wie lange Seile")
            print("und ihre Augen beobachten jede meiner Bewegungen. Für einen Moment habe ich Angst, dass sie mich entdeckt. Zum Glück verliert sie schnell das Interesse und läuft weiter.")
            print()
            print("Mut -5")
            mut -= 5
            ereignisse.append("Katze🐱")

        elif zufall <= 20:
            print()
            print("Unser Staubsaugerroboter🤖 fährt vorbei!")
            print("Plötzlich höre ich ein lautes Surren. Das Geräusch wird immer lauter. Unser Staubsaugerroboter biegt um die Ecke. Normalerweise beachte ich ihn kaum,")
            print("doch jetzt wirkt er wie ein riesiges Fahrzeug. Seine Räder sind größer als ich. Wenn er mich erwischt, könnte er mich einfach einsaugen.")
            print("Schnell verstecke ich mich hinter einem Gegenstand. Erst als das Surren leiser wird, traue ich mich wieder hervor.")
            print()
            print("Mut -8")
            mut -= 8
            ereignisse.append("Staubsaugerroboter🤖")

        if mut < 0:
            mut = 0

        neue_x = position_x
        neue_y = position_y

        if richtung == "w":
            neue_y += 1
        elif richtung == "s":
            neue_y -= 1
        elif richtung == "a":
            neue_x -= 1
        elif richtung == "d":
            neue_x += 1
        elif richtung.startswith("/"):
            pass
        else:
            print("❌Ungültige Eingabe.❌")
            schritte -= 1
            continue

        if richtung in ["w", "a", "s", "d"]:

            if neue_x < -10 or neue_x > 10 or neue_y < -10 or neue_y > 10:
                print("Hier endet mein Zimmer🏠.")
                print("Vor mir ragt die Wand auf wie eine riesige Felswand. Weiter komme ich nicht.")
                schritte -= 1
                continue

            if (neue_x, neue_y) in bett:
                print("Mein Bett🛏️ versperrt mir den Weg.")
                print("Normalerweise springe ich einfach darauf. Doch jetzt wirkt es wie ein riesiger Berg.")
                print("Hier komme ich nicht weiter. Ich muss einen anderen Weg finden.")
                schritte -= 1
                continue

            if (neue_x, neue_y) in schrank:
                print("Ich stehe vor meinem Schrank🗄️.")
                print("Er ragt hoch über mir auf. Für einen Moment überlege ich, ob ich hinaufklettern kann. Doch der Schrank ist viel zu hoch.")
                print("Ich suche einen anderen Weg.")
                schritte -= 1
                continue

            if (neue_x, neue_y) in regal:
                print("Vor mir steht das Regal📚.")
                print("Die Regalbretter ragen weit über meinen Kopf hinaus. Für mich sieht das Regal aus wie ein riesiger Wolkenkratzer.")
                print("So hoch kann ich nicht klettern. Ich muss weiter suchen.")
                schritte -= 1
                continue

            alte_x = position_x
            alte_y = position_y

            position_x = neue_x
            position_y = neue_y

            print("Von", (alte_x, alte_y), "nach", (position_x, position_y))

            if (position_x, position_y) in kekskruemel:
                print("Zwischen ein paar Staubflusen entdecke ich einen Kekskrümel🍪!")
                print("Für mich ist der Krümel fast so groß wie ein Brot. Hungrig beiße ich ein Stück davon ab. Nach den bisherigen Abenteuern tut ein kleiner Snack gut.")
                print("Ich fühle mich sofort besser. Das macht mir wieder Mut.")
                print()
                print("Mut +3")

                mut += 3

                if mut > max_mut:
                    mut = max_mut

                kekskruemel.remove((position_x, position_y))

            if not batterie_gefunden:
                if position_x == batterie_x and position_y == batterie_y:
                    print("Du entdeckst die Batterie!")
                    batterie_gefunden = True
                    print("Ziel aktualiesiert: Bringe die Batterie🔋 zur Maschine⚙️.")
                    print("Die Maschine⚙️ befindet sich bei 📍(0,0).")

        if position_x == maschine_x and position_y == maschine_y:
            print("Du stehst bei der Schrumpfmaschine⚙️.")

        # Sieg

        if batterie_gefunden:
            if position_x == maschine_x and position_y == maschine_y:

                print()
                print("🏆 SIEG 🏆")
                print()
                print("Endlich!")
                print("Nach einer langen Reise durch mein riesiges Kinderzimmer halte ich die Batterie in den Händen. Schnell laufe ich zurück zur Maschine.")
                print("Mit zitternden Händen setze ich die Batterie ein. Bitte funktioniere noch einmal ... Ich drücke den Knopf.")
                print("Sofort beginnt die Maschine zu summen. Ein vertrautes Kribbeln durchströmt meinen Körper.")
                print("Alles um mich herum wird kleiner. Das Bett hat wieder die richtige Größe. Das Regal sieht wieder normal aus. Und auch mein Schreibtisch ist kein riesiger Berg mehr.")
                print("Ich bin wieder normal groß! Erleichtert lasse ich mich auf meinen Stuhl fallen. Meine Erfindung funktioniert tatsächlich.")
                print("Vielleicht sollte ich beim nächsten Test aber etwas vorsichtiger sein.")
                print("Mission erfolgreich abgeschlossen!")
                print()
                print("🖋️📄 ABSCHLUSSBERICHT 🖋️📄")
                print("Name:", name)
                print("Start-Mut🙂:", start_mut)
                print("Verbleibender Mut🙂:", mut)
                print("Endposition📍:", (position_x, position_y))
                print("Schritte👣:", schritte)

                print()
                print("Ereignisse:")

                if len(ereignisse) == 0:
                    print("- Keine")
                else:
                    for ereignis in ereignisse:
                        print("-", ereignis)

                print()
                print("Ergebnis: ERFOLG🏆")

                spiel_aktiv = False

        # Niederlage

        if mut <= 0:

            print()
            print("❌  NIEDERLAGE ❌")
            print()
            print("Ich bleibe stehen. Mein Herz schlägt schnell. Das Zimmer wirkt plötzlich noch größer als zuvor. Das Bett ist ein Berg. Der Schrank eine riesige Wand.")
            print("Die Batterie scheint unerreichbar weit entfernt.")
            print("Ich habe allen Mut verloren. Langsam setze ich mich auf den Boden. Vielleicht war die Reise doch zu gefährlich. Vielleicht hätte ich die Maschine niemals bauen sollen.")
            print("Traurig blicke ich durch das Zimmer. Die Batterie habe ich nicht gefunden. Die Maschine bleibt ausgeschaltet und ich bleibe geschrumpft.")
            print("Mein Abenteuer endet hier.")
            print()

            print("🖋️📄 ABSCHLUSSBERICHT 🖋️📄")
            print("Name:", name)
            print("Start-Mut🙂:", start_mut)
            print("Verbleibender Mut🙂:", mut)
            print("Endposition📍:", (position_x, position_y))
            print("Schritte👣:", schritte)

            print()
            print("Ereignisse:")

            if len(ereignisse) == 0:
                print("- Keine")
            else:
                for ereignis in ereignisse:
                    print("-", ereignis)

            print()
            print("Ergebnis: MISSERFOLG❌")

            spiel_aktiv = False

    print()
    nochmal = input("Möchtest du noch einmal spielen? (j/n): ").lower()

    if nochmal != "j":
        print("Auf Wiedersehen! Ich freue mich auf unser nächstes Abenteuer.")
        break

