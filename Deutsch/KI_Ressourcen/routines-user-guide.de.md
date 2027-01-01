# Aragon Routines: Automationen im Chat erstellen

Mit Aragon Routines richtest Du Automationen für Dein Zuhause ein, indem Du sie
im Aragon-Chat auf Deinem Maestro in Deinen eigenen Worten beschreibst:

- „Schalte an jedem Werktag um 6:45 Uhr das Licht in der Küche ein.“
- „Schließe bei Sonnenuntergang die Rollläden im Wohnzimmer.“
- „Wenn nach 22 Uhr die Haustür aufgeht, sag ‚Die Haustür ist offen‘ im
  Schlafzimmer.“

Der Chat macht aus Deiner Anfrage eine Routine, prüft sie, zeigt Dir, was sie
tun wird, und speichert sie erst, wenn Du zustimmst. Danach läuft die Routine
auf dem Maestro selbst, Tag und Nacht, ob der Chat offen ist oder nicht. Zum
Ausführen braucht eine Routine AI Boost nicht.

Diese erste Fassung der Anleitung behandelt den Aragon-Chat auf Deinem Maestro
mit AI Boost. Routinen brauchen aragon-ai 2.3.6 oder neuer; Daten und Wartezeiten zwischen Aktionen brauchen 2.3.14 oder neuer.
Auslöser für Hilferufe, Antworten auf Fragen und Geräuschereignisse brauchen aragon-ai 2.3.15 und die
Voice Application vom 19.12.2026 oder neuer. Fragen und Sätze an die KI brauchen aragon-ai 2.3.16 und die
Voice Application vom 20.12.2026 oder neuer. Bedingungen für Tag und Nacht und die Rückfrage, wenn Uhrzeit oder
Geräte fehlen, brauchen aragon-ai 2.3.19 oder neuer. Das Aktivierungswort als Auslöser, „ein Fenster ist offen“ und
das Nennen der offenen Fenster brauchen aragon-ai 2.3.22; das Warten bis zum Ende des Gesprächs braucht außerdem die
Voice Application vom 24.12.2026 oder neuer. Ein Gerät wieder so einzustellen wie vorher, braucht aragon-ai 2.3.23.
Zufällige Uhrzeiten, Zeiträume, Zählen und Wartezeiten über eine Stunde brauchen aragon-ai 2.3.25.
Alarme aufs Smartphone und E-Mails brauchen aragon-ai 2.3.26 und aragon-maestro 2.11.0.
KNX-Gruppenadressen mit einem Gateway, das nicht all-KNX ist, brauchen aragon-ai 2.3.32 und aragon-maestro 2.15.1.
Ein beliebiges Licht eines Raums als Auslöser braucht aragon-ai 2.3.38 und aragon-maestro 2.16.0.
Die Schaltflächen zum Speichern brauchen aragon-ai 2.3.39.

## Inhalt

- [Was Du brauchst](#was-du-brauchst)
- [Eine Routine erstellen](#eine-routine-erstellen)
  - [So fängst Du an](#so-fängst-du-an)
  - [Deine Sprache](#deine-sprache)
- [Woraus eine Routine besteht](#woraus-eine-routine-besteht)
- [Beispiele nach Anwendungsfall](#beispiele-nach-anwendungsfall)
  - [Zu einer Uhrzeit](#zu-einer-uhrzeit)
  - [Für einen Zeitraum oder zu einer zufälligen Uhrzeit](#für-einen-zeitraum-oder-zu-einer-zufälligen-uhrzeit)
  - [Bei Sonnenaufgang, Sonnenuntergang, Morgendämmerung, Mittag oder Abenddämmerung](#bei-sonnenaufgang-sonnenuntergang-morgendämmerung-mittag-oder-abenddämmerung)
  - [Wenn sich ein Gerät ändert](#wenn-sich-ein-gerät-ändert)
  - [Wenn in einem Raum irgendein Licht an- oder ausgeht](#wenn-in-einem-raum-irgendein-licht-an--oder-ausgeht)
  - [Wenn ein Wert eine Schwelle überschreitet](#wenn-ein-wert-eine-schwelle-überschreitet)
  - [Wenn eine KNX-Gruppenadresse einen Wert erhält (für Installateure)](#wenn-eine-knx-gruppenadresse-einen-wert-erhält-für-installateure)
  - [Auf einen eigenen gesprochenen Satz](#auf-einen-eigenen-gesprochenen-satz)
  - [Während Du mit Aragon sprichst (Aktivierungswort)](#während-du-mit-aragon-sprichst-aktivierungswort)
  - [Wieder so wie vorher](#wieder-so-wie-vorher)
  - [Nur wenn eine Bedingung gilt](#nur-wenn-eine-bedingung-gilt)
  - [Wenn irgendein Fenster offen ist, und welche](#wenn-irgendein-fenster-offen-ist-und-welche)
  - [Zählen, wie oft etwas geschieht](#zählen-wie-oft-etwas-geschieht)
  - [Mit Verzögerung, einmal am Tag oder nicht zu oft](#mit-verzögerung-einmal-am-tag-oder-nicht-zu-oft)
  - [Nach einem Hilferuf](#nach-einem-hilferuf)
  - [Eine Frage stellen](#eine-frage-stellen)
  - [Das Wetter, eine Suche oder die Nachrichten](#das-wetter-eine-suche-oder-die-nachrichten)
  - [Bei einem Geräuschereignis](#bei-einem-geräuschereignis)
  - [Was eine Routine tun kann](#was-eine-routine-tun-kann)
- [Beispiele zum Ausprobieren](#beispiele-zum-ausprobieren)
  - [Morgens und abends](#morgens-und-abends)
  - [Nur einmal oder an einigen Daten](#nur-einmal-oder-an-einigen-daten)
  - [Licht, Rollläden und Klima](#licht-rollläden-und-klima)
  - [Türen, Fenster und Anwesenheit](#türen-fenster-und-anwesenheit)
  - [Hilferuf und Pflege](#hilferuf-und-pflege)
  - [Alarme aufs Smartphone](#alarme-aufs-smartphone)
  - [E-Mails](#e-mails)
  - [Fragen an die KI (AI Boost)](#fragen-an-die-ki-ai-boost)
  - [Geräusche (Geräuscherkennung)](#geräusche-geräuscherkennung)
  - [Warten und Verzögerungen](#warten-und-verzögerungen)
  - [Für Installateure (Gruppenadressen)](#für-installateure-gruppenadressen)
- [Deine Routinen verwalten](#deine-routinen-verwalten)
- [Hinweise in der Vorschau](#hinweise-in-der-vorschau)
- [Eingebaute Sicherheit](#eingebaute-sicherheit)
- [Noch nicht möglich](#noch-nicht-möglich)
- [Gut zu wissen](#gut-zu-wissen)

## Was Du brauchst

- **AI Boost eingerichtet und eingeschaltet** auf Deinem Maestro. Falls Du es noch nicht eingerichtet hast, siehe [AI Boost einrichten](cloud-ai-server-setup-guide.de.md).
- **Deine Räume, Geräte und Satelliten eingerichtet** auf der Maestro-Seite.
  Eine Routine kann nur verwenden, was der Maestro kennt.
- Für Routinen, die auf **Geräte oder KNX-Werte** reagieren (ein Licht wird
  geschaltet, eine Temperatur, ein Fensterkontakt): ein reines KNX-Gateway
  (all-KNX) mit dem Aragon-KNX-Dienst. Routinen, die zu einer Uhrzeit, bei
  Sonnenaufgang oder -untergang oder auf einen gesprochenen Satz laufen,
  funktionieren mit jedem Gateway.
- Für Routinen auf eine **KNX-Gruppenadresse** mit einem anderen Gateway: eine
  **KNX-Schnittstelle**, eingerichtet auf der Maestro-Seite unter **Gateway und Geräte**.

## Eine Routine erstellen

1. Öffne den Chat mit **Aragon KI-Chat** oben auf der Maestro-Seite. **Aragon
   Routines** ist in jedem neuen Gespräch schon eingeschaltet.
2. Beschreibe, was wann und wo passieren soll. Nenne Raum, Gerät und
   Satellit so, wie sie auf der Maestro-Seite heißen.
3. Der Chat liest Deine Räume, Geräte und Satelliten, prüft jeden Befehl mit
   dem Maestro und zeigt Dir eine **Vorschau**: wann die Routine läuft, was
   sie tut, und eventuelle Hinweise.
4. Lies die Vorschau. Wenn etwas nicht stimmt, sag es („mach 7 Uhr daraus“,
   „nur an Werktagen“). Der Chat ändert die Routine und zeigt eine neue
   Vorschau.
5. Wenn alles stimmt, klicke über dem Textfeld auf **Ja, speichern** oder
   antworte mit **Ja**, in jeder Sprache („ja“, „yes“, „oui“, „sí“ ...). Erst
   dann wird die Routine gespeichert, und sie ist sofort aktiv.

Der Chat zeigt Dir die Vorschau, bevor er eine Routine speichert. Sofort
speichert er nur, wenn Deine Anfrage das schon sagt, zum Beispiel „... und
speichere sie gleich“.

### So fängst Du an

Eine Anfrage, die sagt, wann etwas passieren soll („jeden Tag um 7 Uhr“,
„wenn ich ... sage“, „in 10 Minuten“), wird ohne Weiteres zu einer Routine.
Eine Anfrage, die der Chat sofort ausführen kann, führt er sofort aus: „Schalte
das Licht in der Küche ein und sag Guten Morgen“ schaltet das Licht jetzt ein.
Damit Du sicher eine Routine bekommst, beginne mit „Erstelle eine Routine:“
oder „Mach eine Routine, die ...“:

- „Erstelle eine Routine: Wenn ich ‚Guten Morgen‘ sage, schalte das Licht in
  der Küche ein und sag ‚Guten Morgen‘.“
- „Mach eine Routine, die jeden Tag um 23 Uhr überall das Licht ausschaltet.“
- Auch in anderen Sprachen: „Skapa en rutin: ...“, „Crea una rutina: ...“,
  „Maak een routine: ...“.

Fehlt in der Anfrage, wann oder mit welchen Geräten etwas passieren soll, fragt
der Chat nach, bevor er eine Routine vorbereitet, statt selbst etwas zu wählen.
Auf „Mach morgens das Licht an“ fragt er: um wie viel Uhr, an welchen Tagen und
welche Lichter. Nach „morgens“ und „abends“ fragt er immer, denn sie richten
sich nach Deinem Tag, nicht nach der Sonne. „Nachts“ und „wenn es dunkel ist“
brauchen keine Rückfrage (siehe
[Nur wenn eine Bedingung gilt](#nur-wenn-eine-bedingung-gilt)).

### Deine Sprache

Du kannst in jeder Sprache schreiben, die AI Boost unterstützt. Der Chat
antwortet in Deiner Sprache. Befehle, die die Routine an den Maestro schickt,
werden in die Sprache des Maestro übersetzt und geprüft, bevor die Routine
gespeichert wird.

Texte, die die Routine **spricht**, behalten Deine eigenen Worte. Sie werden
mit der Stimme für diese Sprache gesprochen, wenn der Maestro eine hat: die
eigenen Stimmen des Maestro (Englisch, Deutsch, Französisch) und die Stimme
der zu Hause gesprochenen Sprache (auf der Seite Stimmen). Gibt
es für die Sprache des Textes keine Stimme, weist die Vorschau darauf hin, und
der Text würde mit der englischen Stimme gelesen. Du kannst den Text dann in
einer Sprache schreiben, für die es eine Stimme gibt, oder diese Sprache als
zu Hause gesprochene Sprache einstellen.

All diese Anfragen ergeben eine Routine, jede in ihrer eigenen Sprache:

- „Skapa en rutin: varje vardag kl. 6:45, tänd lampan i köket.“ (Schwedisch)
- „Todos los días a las 7:00, abre las persianas del dormitorio.“ (Spanisch)
- „Make a routine: when I say 'good night', turn off all the lights.“
  (Englisch)
- „Quando la porta d'ingresso si apre dopo le 22:00, accendi la luce nel
  corridoio.“ (Italienisch)

## Woraus eine Routine besteht

Jede Routine hat:

| Teil | Was es ist | Beispiele |
| --- | --- | --- |
| **Ein Auslöser** | Was sie startet | eine feste oder zufällige Uhrzeit (jede Woche, für einen Zeitraum oder an Daten, die Du nennst), Sonnenaufgang oder -untergang, ein Gerät ändert sich, ein Wert überschreitet eine Schwelle, ein gesprochener Satz, das Aktivierungswort, die Antwort auf einen Hilferuf, die Antwort auf eine Frage, ein Geräuschereignis |
| **Bedingungen** (optional) | Was beim Start außerdem gelten muss | nur zwischen 22 und 6 Uhr; nur nachts (zwischen Sonnenuntergang und Sonnenaufgang); nur wenn der Rollladen offen ist; nur wenn irgendein Fenster offen ist |
| **Optionen** (optional) | Wie sie läuft | erst 10 Minuten warten; höchstens einmal am Tag; mindestens eine Stunde zwischen zwei Läufen |
| **Aktionen** (eine oder mehrere) | Was sie tut | ein Maestro-Befehl, eine gesprochene Nachricht, eine Ja/Nein-Frage, ein Satz an die KI (das Wetter, eine Suche), ein KNX-Wert, eine Wartezeit zwischen Aktionen, Zählen |

## Beispiele nach Anwendungsfall

Die Beispiele verwenden Räume und Geräte wie „Wohnzimmer“ oder „Sofa“.
Verwende Deine eigenen Namen.

### Zu einer Uhrzeit

- „Öffne jeden Tag um 7 Uhr die Rollläden im Schlafzimmer.“
- „Schalte an jedem Werktag um 6:45 Uhr das Licht in der Küche ein.“
- „Öffne am Samstag und Sonntag um 9 Uhr alle Rollläden.“
- „Schalte jeden Tag um 23 Uhr überall das Licht aus.“

Tage können jeder Tag sein, Werktage (Montag bis Freitag) oder beliebige
Wochentage, die Du nennst.

- „Öffne morgen um 8 Uhr die Rollläden im Schlafzimmer.“
- „Schalte am 22. und 24. Dezember um 17 Uhr das Gartenlicht ein.“
- „Schalte in 10 Minuten das Licht im Büro aus.“

Statt an Wochentagen kann eine Routine an Daten laufen, die Du nennst (bis zu
31, innerhalb des nächsten Jahres): einmal oder an einigen Daten. Das geht auch
mit Sonnenaufgang und Sonnenuntergang. Für „um 17 Uhr ein und um 23 Uhr aus“
erstellt der Chat zwei Routinen mit denselben Daten. Vor dem Speichern fragt
der Chat, was nach dem letzten Datum geschehen soll: Die Routine kann sich
selbst löschen oder als beendet in der Liste bleiben. Eine beendete Routine ist
pausiert; gib ihr neue Daten, um sie wieder zu nutzen, oder lösche sie.

### Für einen Zeitraum oder zu einer zufälligen Uhrzeit

- „Schalte in den nächsten zwei Wochen jeden Tag zwischen 17 und 19 Uhr das
  Licht im Wohnzimmer ein. Schalte es 3 Stunden später wieder aus.“
- „Schließe bis zum 15. Januar jeden Tag bei Sonnenuntergang die Rollläden.“
- „Schalte vom 1. bis 26. Februar an Werktagen um 6:30 Uhr das Licht in der
  Küche ein.“

„Zwischen 17 und 19 Uhr“ bedeutet: einmal am Tag zu einer zufälligen Uhrzeit,
jeden Tag zu einer neuen. So wirkt das Haus bewohnt, während Du weg bist. Das
Zeitfenster muss innerhalb eines Tages liegen. Meinst Du „um 17 Uhr ein und um
19 Uhr aus“, sag es so.

„3 Stunden später“ zählt ab der zufälligen Uhrzeit. Pausierst oder löschst Du
die Routine in diesen 3 Stunden, bleibt das Licht an.

Ein Zeitraum kann jeden Tag umfassen oder die Wochentage, die Du nennst. Der
erste und der letzte Tag zählen mit, und die Vorschau zeigt beide Daten. Nach
dem letzten Tag löscht sich die Routine selbst oder bleibt als beendet in der
Liste, wie Du es willst.

### Bei Sonnenaufgang, Sonnenuntergang, Morgendämmerung, Mittag oder Abenddämmerung

- „Schließe jeden Tag bei Sonnenuntergang die Rollläden im Wohnzimmer.“
- „30 Minuten nach Sonnenaufgang sag ‚Guten Morgen, Zeit aufzustehen‘ auf dem
  Satelliten im Schlafzimmer.“
- „Schalte 15 Minuten vor Sonnenuntergang das Gartenlicht ein.“
- „Öffne an Werktagen bei Sonnenaufgang die Rollläden in der Küche, aber nicht
  vor 6 Uhr und nicht nach 7:30 Uhr.“

Die Sonnenzeiten werden jeden Tag für den auf Deinem Maestro gespeicherten Ort
berechnet. „Nicht vor“ und „nicht nach“ halten eine Sonnen-Routine in den
Stunden, die Du willst, zum Beispiel im Sommer und im Winter.

### Wenn sich ein Gerät ändert

- „Wenn das Licht Sofa im Wohnzimmer eingeschaltet wird, sag ‚Licht an‘ auf
  dem Satelliten im Wohnzimmer.“
- „Wenn der Rollladen im Büro herunterfährt, schalte die Schreibtischlampe aus.“
- „Wenn das Licht im Flur am Schalter eingeschaltet wird, schalte das Licht an
  der Treppe ein.“

„Am Schalter“ (von Hand geschaltet) heißt, dass die Routine nur auf den Taster
oder Schalter reagiert, nicht auf Sprachbefehle, Apps oder andere Automationen.
Ohne diesen Zusatz reagiert die Routine auf jede Änderung.

Ein Neustart des Maestro ist keine Änderung: War das Fenster vorher offen und ist es danach
noch offen, läuft „Wenn das Fenster geöffnet wird, …“ nicht noch einmal.

### Wenn in einem Raum irgendein Licht an- oder ausgeht

- „Wenn in der Küche ein Licht angeht, spiele dort Musik.“
- „Wenn in der Küche alle Lichter aus sind, stoppe die Musik.“
- „Wenn nach 23 Uhr im Flur ein Licht angeht, sag im Schlafzimmer ‚Jemand ist
  auf‘.“

Du nennst keine Lampe: Jedes Licht und jeder Dimmer des Raums zählt, egal wer
schaltet. Lichter, die später dazukommen, zählen mit. Die Vorschau nennt die
Lichter, die sie findet.

- **Ein Licht geht an**: Die Routine läuft einmal, beim ersten Licht. Ein
  zweites Licht oder Dimmen startet sie nicht noch einmal. Sie ist wieder
  bereit, wenn alle Lichter des Raums aus sind.
- **Alle Lichter sind aus**: Die Routine läuft einmal, wenn das letzte Licht
  ausgeht.
- „Am Schalter“ geht auch hier: Dann zählt nur ein von Hand geschaltetes Licht.
- Ein Neustart des Maestro, während ein Licht an ist, startet die Routine nicht.
- Eine Steckdose zählt nicht als Licht, auch wenn eine Lampe daran hängt. Der Installateur
  kann dieses Gerät als Licht einrichten.

Das braucht ein all-KNX-Gateway. Für eine einzelne Lampe nenne sie („Wenn das
Licht Sofa eingeschaltet wird, …“).

### Wenn ein Wert eine Schwelle überschreitet

Für Sensoren und Dimmer: Temperatur, Helligkeit, Wind, die Stufe eines Dimmers.

- „Wenn die Temperatur im Wohnzimmer über 26 Grad steigt, schließe die
  Rollläden im Wohnzimmer.“
- „Wenn die Helligkeit draußen 5 Minuten lang unter 50 Lux liegt, schalte das
  Licht im Flur ein.“
- „Wenn die Windgeschwindigkeit über 10 m/s steigt, fahre die Markise ein.“

Eine Schwellen-Routine läuft einmal, wenn der Wert die Schwelle überschreitet,
und ist wieder bereit, nachdem der Wert zurückgegangen ist (Du kannst die Stufe
nennen, bei der sie wieder scharf wird, zum Beispiel „und erst wieder, nachdem
sie unter 24 Grad gefallen ist“). „5 Minuten lang“ heißt, dass der Wert so
lange über der Schwelle bleiben muss.

### Wenn eine KNX-Gruppenadresse einen Wert erhält (für Installateure)

- „Wenn die Gruppenadresse 1/5/4 den Wert 1 erhält, schalte das Licht im Büro
  ein.“
- „Wenn 3/1/10 über 800 steigt, schließe alle Rollläden.“

Eine Gruppenadresse brauchst du nur für etwas, das kein Gerät des Hauses ist,
zum Beispiel einen Taster an der Wand oder eine Zentraladresse. Für eine Lampe,
einen Rollladen oder ein anderes Gerät beschreibst du stattdessen das Gerät
(„Wenn das Licht Sofa eingeschaltet wird, …“): Der Chat beobachtet das Gerät
selbst und braucht keine Adresse. Der Chat fragt nach der Gruppenadresse und
ihrem Datenpunkttyp; der Installateur findet beide im ETS-Projekt. Eine
Ein/Aus-Adresse braucht aragon-ai 2.3.8 oder neuer.

„Erhält“ bedeutet, dass ein Wert an die Adresse gesendet wird, auch wenn es derselbe Wert
wie vorher ist. Wird die Adresse nur gelesen, zum Beispiel mit **Wert lesen** auf der Seite
**Alarme**, läuft die Routine nicht.

Mit einem Gateway, das nicht all-KNX ist, braucht das eine KNX-Schnittstelle, siehe
[Was Du brauchst](#was-du-brauchst).

### Auf einen eigenen gesprochenen Satz

- „Wenn ich ‚Filmabend‘ sage, schließe die Rollläden im Wohnzimmer und stelle
  das Licht Sofa auf 20 Prozent.“
- „Wenn jemand ‚Gute Nacht‘ sagt, schalte alle Lichter aus und sag ‚Schlaf
  gut‘ auf dem Satelliten, der es gehört hat.“

Sag den Satz als ganzen Satz, so wie Du ihn geschrieben hast. Ist der Satz
auch ein normaler Maestro-Befehl, führt der Maestro den Befehl aus, und die
Routine läuft zusätzlich. Eine gesprochene Antwort kann an den Satelliten
gehen, der den Satz gehört hat.

### Während Du mit Aragon sprichst (Aktivierungswort)

Eine Routine kann starten, sobald ein Satellit das Aktivierungswort hört, noch
bevor Du den Befehl sagst, und warten, bis das Gespräch zu Ende ist:

- „Wenn im Wohnzimmer das Aktivierungswort gehört wird und der Ventilator an
  ist, schalte den Ventilator aus, warte, bis das Gespräch zu Ende ist, und
  schalte ihn wieder ein.“

Das Gespräch ist zu Ende, wenn die Antwort gesprochen wurde, auch wenn AI Boost
dafür ein paar Sekunden braucht, oder wenn nichts mehr gesagt wird. Nach einem
Befehl ohne gesprochene Antwort dauert das einige Sekunden. Die Routine wartet
höchstens eine Minute, auf Wunsch bis zu 10 Minuten.

Nennst Du keinen Satelliten, startet die Routine an jedem Satelliten. Im
Beispiel verhindert „und der Ventilator an ist“, dass die Routine einen
Ventilator einschaltet, der aus war.

### Wieder so wie vorher

Eine Routine kann sich merken, wie ein Gerät war, und es später zurückstellen:
die Helligkeit eines Dimmers, die Position eines Rollladens, die
Solltemperatur oder Ein und Aus.

- „Wenn im Wohnzimmer das Aktivierungswort gehört wird, dimme das Tischlicht auf
  10 Prozent, solange ich mit Aragon spreche. Danach soll es wieder so sein wie
  vorher.“
- „Wenn das Fenster im Wohnzimmer aufgeht, stelle die Heizung dort auf 7 Grad.
  Wenn es zugeht, stelle die Heizung wieder so ein wie vorher.“

Aus dem zweiten Beispiel werden zwei Routinen, die zusammengehören: Behalte
oder lösche beide.

Änderst Du oder etwas anderes das Gerät in der Zwischenzeit, bleibt es so, wie
es jetzt ist: Ein Licht, das Du während des Gesprächs ausschaltest, bleibt aus.

Die Heizung wird immer auf die gemerkte Temperatur zurückgestellt, damit ein
Raum nicht aus Versehen kalt bleibt. Das ersetzt auch eine Temperatur, die
jemand bei offenem Fenster einstellt: Stelle die gewünschte Temperatur nach dem
Schließen ein.

Du kannst in der Anfrage das andere Verhalten verlangen; die Vorschau sagt,
welches gilt.

Das geht mit KNX-Geräten aus der Geräteliste des Maestro, nicht mit Musik,
Szenen oder einem Fernseher.

### Nur wenn eine Bedingung gilt

- „Wenn die Haustür zwischen 22 und 6 Uhr aufgeht, schalte das Licht im Flur
  ein.“
- „Öffne um 8 Uhr die Rollläden im Schlafzimmer, aber nur, wenn der
  Fensterkontakt geschlossen ist.“
- „Wenn nachts die Haustür aufgeht, schalte das Licht im Flur ein.“
- „Wenn der Bewegungsmelder im Flur jemanden erkennt und es dunkel ist, schalte
  das Licht im Flur auf 20 Prozent.“

Alle Bedingungen müssen gelten, wenn der Auslöser eintritt.

„Nachts“ und „wenn es dunkel ist“ heißt zwischen Sonnenuntergang und
Sonnenaufgang, „tagsüber“ zwischen Sonnenaufgang und Sonnenuntergang. Die
Sonnenzeiten werden jeden Tag für den Standort berechnet, der auf Deinem Maestro
gespeichert ist; die Nacht ist also im Winter länger als im Sommer. Für
dunklere Grenzen sag „nach der Abenddämmerung“ oder „wenn es ganz dunkel ist“:
dann gilt die Zeit zwischen Abenddämmerung und Morgendämmerung. Du kannst auch
beide Grenzen verschieben: „nachts, ab 30 Minuten nach Sonnenuntergang“ lässt
die Nacht 30 Minuten nach Sonnenuntergang beginnen und 30 Minuten vor
Sonnenaufgang enden (bis zu 2 Stunden). Die Vorschau nennt die Grenzen, zum
Beispiel „nur nachts, zwischen Sonnenuntergang und Sonnenaufgang“.

„Dunkel im Raum“ nutzt einen Helligkeitssensor in diesem Raum, wenn der Maestro
einen kennt. Tag und Nacht der Super Scenes sind feste Uhrzeiten, die auf der
Maestro-Seite eingestellt werden; Tag und Nacht einer Routine richten sich nach
der Sonne.

### Wenn irgendein Fenster offen ist, und welche

Eine Bedingung kann mehrere Geräte betrachten und gilt, wenn mindestens eines
davon in einem Zustand ist. Ein gesprochener Text kann diese Geräte nennen:

- „Wenn die Haustür aufgeht und irgendein Fenster offen ist, sag im Flur,
  welche Fenster offen sind.“
- „Sag jeden Tag um 22 Uhr im Wohnzimmer, welche Lichter noch an sind. Wenn
  keines an ist, sag ‚Alle Lichter sind aus.‘“

Die Routine sagt dann zum Beispiel: „Noch offen: das Küchenfenster, das
Badfenster und die Balkontür.“ Ohne Text für „keines“ wird nichts gesagt, wenn
nichts offen ist.

Der Chat wählt die Geräte nach ihren Namen auf der Maestro-Seite aus und
schreibt in der Sprache des Textes, wie sie ausgesprochen werden. Die Vorschau
listet sie auf: Prüfe, ob alle Deine Fenster dabei sind. Ein später
hinzugefügtes Fenster ist erst dabei, wenn Du die Routine änderst. Dafür
braucht es Fenster- oder Türkontakte, die der Maestro kennt; gibt es keine,
sagt der Chat es Dir.

### Zählen, wie oft etwas geschieht

- „Zähle, wie oft die Haustür jeden Tag geöffnet wird, und sag es mir um 21 Uhr
  im Wohnzimmer.“

Der Chat erstellt zwei Routinen, die zusammengehören: Eine zählt, die andere
sagt die Zahl, zum Beispiel „Haustür heute geöffnet: 5 Mal.“ Behalte oder lösche
beide.

Der Zähler beginnt jeden Tag um Mitternacht wieder bei 0. Zählen über eine Woche
oder einen Monat ist nicht möglich.

### Mit Verzögerung, einmal am Tag oder nicht zu oft

- „Wenn das Licht Sofa zwischen 22 und 6 Uhr eingeschaltet wird, schalte es
  nach 10 Minuten wieder aus.“
- „Wenn das Licht im Bad angeht, schalte 2 Minuten später den Lüfter ein, aber
  nicht, wenn das Licht bis dahin wieder aus ist.“
- „Wenn der Bewegungsmelder im Flur auslöst, schalte das Licht im Flur ein,
  höchstens einmal am Tag.“
- „Wenn die Türklingel gedrückt wird, sag ‚Es ist jemand an der Tür‘ auf allen
  Satelliten, höchstens alle 5 Minuten.“

Nach einer Verzögerung werden die Bedingungen noch einmal geprüft, bevor die
Routine handelt.

### Nach einem Hilferuf

Ein Hilferuf beginnt, wenn jemand „Hilfe“ zu einem Satelliten sagt: Der
Maestro fragt „Soll ich jetzt Hilfe rufen?“. Eine Routine kann auf die Antwort
starten:

- „Wenn ein Hilferuf mit Nein beantwortet wird, warte 10 Minuten und sag ‚Ich
  hoffe, es ist noch alles in Ordnung. Wenn Du etwas brauchst, ruf einfach um
  Hilfe‘ auf dem Satelliten, der gefragt hat.“
- „Wenn ein Hilferuf mit Ja beantwortet wird, schalte alle Lichter ein.“
- „Wenn ein Hilferuf keine Antwort bekommt, schalte das Licht im Flur ein.“
- „Wenn Hilfe gerufen wird, öffne die Rollläden im Schlafzimmer.“

„Der Satellit, der gefragt hat“ ist der Satellit, an dem der Hilferuf
begonnen hat. Eine Routine startet auf den Hilferuf, sie ersetzt ihn nicht:
Der Hilferuf selbst funktioniert wie bisher.

### Eine Frage stellen

Eine Routine kann auf einem Satelliten eine Ja/Nein-Frage stellen und nach der
Antwort etwas sagen:

- „Frag jeden Abend um 20 Uhr in der Küche ‚Hast Du Deine Medizin genommen?‘.
  Bei Ja sag ‚Gut.‘, bei Nein sag ‚Bitte nimm sie jetzt.‘, wenn niemand
  antwortet, sag ‚Vergiss Deine Medizin nicht.‘“
- „Frag an jedem Werktag um 7:30 Uhr im Flur ‚Hast Du Deine Schlüssel?‘. Bei
  Nein sag ‚Sie liegen auf dem Regal.‘“

Das alles ist eine Routine. Ohne Text für eine Antwort wird nach dieser
Antwort nichts gesagt. Die Person antwortet mit Ja oder Nein; mit AI Boost auch
in der zu Hause gesprochenen Sprache, und auch eine längere Antwort wie „Ja,
habe ich“ zählt. Antwortet niemand innerhalb von etwa 10 Sekunden, gilt die
Frage als nicht beantwortet.

Um nach einer Antwort etwas anderes zu tun als zu sprechen, zum Beispiel ein
Licht zu schalten, erstellt der Chat eine zweite Routine, die auf diese
Antwort startet:

- „Wenn die Antwort auf die Medizin-Frage Nein ist, schalte das Licht in der
  Küche ein.“

Die Frage wird mit der Stimme der zu Hause gesprochenen Sprache gesprochen
(sonst mit der eigenen Stimme des Maestro); schreib sie also in dieser
Sprache. Die Vorschau weist darauf hin, wenn das nicht so ist.

### Das Wetter, eine Suche oder die Nachrichten

Eine Routine kann dem Maestro einen Satz sagen, als hättest Du ihn an einem
Satelliten gesagt. Die Antwort wird dort gesprochen:

- „Wenn ich ‚Guten Morgen‘ sage, schalte das Licht in der Küche ein, sag
  ‚Guten Morgen‘ und lies dann die Wettervorhersage für heute vor.“
- „Sag mir jeden Tag um 7 Uhr die Wettervorhersage für heute auf dem
  Satelliten im Schlafzimmer.“
- „Frag den Maestro jeden Sonntag um 10 Uhr nach den neuesten Nachrichten,
  auf dem Satelliten in der Küche.“

Mit AI Boost geht das für alles, was Du per Sprache fragen kannst: das Wetter,
eine Suche, die Nachrichten, eine Rechnung oder einen Befehl in der zu Hause
gesprochenen Sprache. Ohne AI Boost funktionieren nur die eigenen Befehle des
Maestro; die Vorschau weist darauf hin.

### Bei einem Geräuschereignis

Mit eingeschalteter Geräuscherkennung (Sound Event Detection) kann eine
Routine starten, wenn der Maestro einen Alarm (Rauchmelder, Sirene), ein
menschliches Geräusch, ein Haushaltsgeräusch oder ein Tier hört:

- „Wenn ein Alarmton zu hören ist, sag ‚Ein Alarm ertönt‘ auf allen
  Satelliten.“
- „Wenn ein Hund eine Weile bellt, schalte das Licht im Garten ein.“

Geräuschereignisse gelten für das ganze Haus: Für ein Geräusch kann eine
Routine nicht „auf dem Satelliten, der es gehört hat“ antworten.

### Was eine Routine tun kann

- **Jeder Maestro-Befehl**: Licht, Dimmer, Rollläden, Szenen, Heizung, Musik,
  so wie Du es dem Maestro sagen würdest. „Schalte überall das Licht aus“,
  „Stelle die Heizung im Büro auf 21 Grad“, „Starte die Szene Abend“.
- **Mehrere Aktionen nacheinander**: „Schließe die Rollläden, dann dimme das
  Licht auf 30 Prozent.“
- **Alle Räume außer einigen**: „Schließe die Rollläden in allen Räumen außer
  dem Schlafzimmer.“
- **Eine Nachricht sprechen**: auf einem Satelliten, auf dem Satelliten, der
  einen gesprochenen Satz gehört oder beim Hilferuf gefragt hat, oder auf allen
  Satelliten.
- **Eine Ja/Nein-Frage stellen** auf einem Satelliten, mit dem, was nach Ja,
  Nein oder ohne Antwort gesagt wird (siehe [Eine Frage stellen](#eine-frage-stellen)).
- **Dem Maestro einen Satz sagen**, als wäre er an einem Satelliten gesprochen,
  mit der Antwort dort: das Wetter, eine Suche, die Nachrichten (siehe [Das Wetter, eine Suche oder die Nachrichten](#das-wetter-eine-suche-oder-die-nachrichten); AI
  Boost).
- **Einen KNX-Wert schreiben** an ein Gerät, über Gerät und Befehl. Direkt an
  eine Gruppenadresse zu schreiben ist nur in diesem Chat möglich, für
  Installateure.
- **Zwischen Aktionen warten**: „Schalte das Licht im Flur ein, warte 5
  Minuten, schalte es aus.“ Alle Wartezeiten einer Routine zusammen dauern
  höchstens 12 Stunden. Startet der Maestro während einer Wartezeit neu, macht
  die Routine danach weiter. Eine Routine kann auch warten, bis das Gespräch an
  einem Satelliten zu Ende ist (siehe
  [Während Du mit Aragon sprichst (Aktivierungswort)](#während-du-mit-aragon-sprichst-aktivierungswort)). Der Chat selbst kann nicht warten: Bei „Schalte das
  Licht ein, warte 5 Sekunden, schalte es aus“ schaltet er das Licht ein und
  bietet für den Rest eine Routine an.

## Beispiele zum Ausprobieren

Fertige Anfragen zum Kopieren in den Chat. Verwende Deine eigenen Namen für
Räume, Geräte und Satelliten. Jedes Beispiel sagt, was es braucht, wenn es
mehr als einen üblichen Maestro braucht.

### Morgens und abends

- „Öffne an jedem Werktag um 6:30 Uhr die Rollläden im Schlafzimmer und sag
  ‚Guten Morgen, Zeit aufzustehen‘ auf dem Satelliten im Schlafzimmer.“
- „Öffne am Samstag und Sonntag um 9 Uhr alle Rollläden.“
- „Schließe jeden Tag bei Sonnenuntergang überall die Rollläden außer im Büro.“
- „Schalte jeden Tag um 23:30 Uhr überall das Licht aus.“
- „Wenn ich ‚Guten Morgen‘ sage, öffne die Rollläden im Schlafzimmer, schalte
  das Licht in der Küche ein und lies die Wettervorhersage für heute vor.“
  (AI Boost)
- „Erstelle eine Routine: Wenn ich ‚Gute Nacht‘ sage, schalte alle Lichter aus,
  schließe alle Rollläden und sag ‚Schlaf gut‘ auf dem Satelliten, der es
  gehört hat.“
- „Todos los días laborables a las 6:30, abre las persianas del dormitorio.“
  (auf Spanisch)

### Nur einmal oder an einigen Daten

- „Schalte in 20 Minuten das Licht im Kinderzimmer aus.“
- „Sag morgen um 6 Uhr ‚Denk an den Flug um 9‘ auf dem Satelliten im
  Schlafzimmer.“
- „Schalte am 24., 25. und 26. Dezember um 16 Uhr das Gartenlicht ein und um
  23 Uhr wieder aus.“ (zwei Routinen mit denselben Daten)
- „Stelle vom 1. bis 7. Januar jeden Tag um 8 Uhr die Heizung im Gästezimmer
  auf 21 Grad.“ (Heizungssteuerung)
- „Wir sind bis zum 9. Januar weg: Schalte jeden Tag zwischen 18 und 20 Uhr das
  Licht im Büro ein und 2 Stunden später wieder aus.“ (zufällige Uhrzeit)

### Licht, Rollläden und Klima

- „Wenn das Licht Sofa nach 22 Uhr am Schalter eingeschaltet wird, dimme es auf
  30 Prozent.“
- „Wenn das Licht im Flur eingeschaltet wird, schalte es nach 5 Minuten wieder
  aus.“
- „Wenn zwischen 6 und 9 Uhr in der Küche ein Licht angeht, spiele dort Radio.“
- „Wenn das Licht Sofa nachts eingeschaltet wird, schalte es nach einer Stunde
  wieder aus.“
- „Wenn die Temperatur im Wohnzimmer über 26 Grad steigt, schließe die
  Rollläden im Wohnzimmer.“ (Temperatursensor)
- „Wenn der Wind über 10 m/s steigt, fahre die Markise ein, höchstens einmal
  pro Stunde.“ (Wetterstation)
- „Wenn die Helligkeit draußen unter 30 Lux fällt, schalte das Gartenlicht
  ein.“ (Helligkeitssensor)

### Türen, Fenster und Anwesenheit

- „Wenn die Haustür zwischen 22 und 6 Uhr aufgeht, schalte das Licht im Flur
  ein und sag ‚Die Haustür ist offen‘ im Schlafzimmer.“ (Türkontakt)
- „Wenn der Präsenzmelder im Flur zwischen 18 und 6 Uhr jemanden erkennt,
  schalte das Licht im Flur ein und 3 Minuten später wieder aus.“
  (Präsenzmelder)
- „Wenn um 22 Uhr das Fenster im Bad noch offen ist, sag ‚Das Badfenster ist
  offen‘ im Wohnzimmer.“ (Fensterkontakt)
- „Wenn die Haustür aufgeht und es dunkel ist, schalte das Licht im Flur und in
  der Einfahrt ein.“ (Türkontakt)
- „Wenn um 22:30 Uhr irgendein Fenster offen ist, sag im Schlafzimmer, welche
  Fenster offen sind.“ (Fensterkontakte)
- „Wenn das Fenster im Büro aufgeht, stelle die Heizung dort auf 7 Grad; wenn es
  zugeht, stelle sie wieder so ein wie vorher.“ (Fensterkontakt, Thermostat)

### Hilferuf und Pflege

- „Wenn ein Hilferuf mit Nein beantwortet wird, warte 10 Minuten und sag ‚Ich
  hoffe, es ist noch alles in Ordnung‘ auf dem Satelliten, der gefragt hat.“
- „Wenn ein Hilferuf mit Ja beantwortet wird, schalte im ganzen Haus das Licht
  ein.“
- „Frag jeden Abend um 20 Uhr im Wohnzimmer ‚Hast Du Deine Medizin
  genommen?‘. Bei Ja sag ‚Gut.‘, bei Nein sag ‚Bitte nimm sie jetzt.‘, wenn
  niemand antwortet, sag ‚Vergiss Deine Medizin nicht.‘“
- „Frag jeden Tag um 15 Uhr in der Küche ‚Hast Du etwas getrunken?‘. Bei Nein
  sag ‚Bitte trink ein Glas Wasser.‘“
- „Skapa en rutin: fråga varje kväll kl. 20 i köket 'Har du tagit din
  medicin?'. Om ja, säg 'Bra.', om nej, säg 'Ta den nu.'“ (auf Schwedisch; die
  Texte werden auf Schwedisch gesprochen, Schwedisch muss also die zu Hause
  gesprochene Sprache sein)
- „Wenn niemand auf die Medizin-Frage antwortet, sag ‚Denk an Deine
  Abendmedizin‘ auf allen Satelliten.“

### Alarme aufs Smartphone

Dafür muss der Alarmdienst mit Deinen Kontakten eingerichtet sein, auf der Seite **Alarme** des
Maestro: siehe
[Aragon-Alarmdienst](alarm-service-user-guide.de.md).

- „Wenn der Wassersensor in der Küche Wasser meldet, sende einen Notfallalarm
  ‚Wasser in der Küche‘.“ (Wassersensor über KNX) Ein Notfallalarm wiederholt sich
  auf den Smartphones, bis jemand ihn bestätigt.
- „Wenn die Gefriertruhe im Keller 30 Minuten lang über -10 Grad liegt, sende einen
  Alarm ‚Die Gefriertruhe wird warm‘.“ (Temperatursensor)

### E-Mails

Dafür muss auf der Seite **Alarme** des Maestro Gmail eingerichtet sein. Eine Routine kann nur
an die E-Mail-Adresse eines Kontakts schreiben, der dort steht, oder an eine Adresse unter
**E-Mails aus Routinen**: siehe
[Aragon-Alarmdienst](alarm-service-user-guide.de.md#alarme-und-e-mails-aus-routinen).

- „Sende jeden Tag um 6 Uhr eine E-Mail an anna@example.com mit einem Bericht über
  Probleme des Aragon-Systems.“ Du erhältst eine kurze Zusammenfassung, auch wenn es
  keine Probleme gibt: Kommt keine E-Mail, sieh nach dem Maestro oder seiner
  Internetverbindung.
- „Sende jeden Montag um 6 Uhr einen ausführlichen technischen Bericht über das
  Aragon-System an service@example.com.“ Der ausführliche Bericht nennt jede Prüfung.
- „Sende am 31. Dezember um 18 Uhr eine E-Mail an anna@example.com: ‚Denk daran, die
  Pumpe auszuschalten‘.“

### Fragen an die KI (AI Boost)

- „Lies jeden Tag um 7 Uhr die Wettervorhersage für heute auf dem Satelliten in
  der Küche vor.“
- „Wenn ich ‚Was gibt es Neues‘ sage, sag mir die neuesten Nachrichten auf dem
  Satelliten, der es gehört hat.“
- „Frag den Maestro jeden Freitag um 17 Uhr, wie das Wetter am Wochenende
  wird, auf dem Satelliten im Wohnzimmer.“

### Geräusche (Geräuscherkennung)

- „Wenn ein Alarmton zu hören ist, schalte alle Lichter ein und sag ‚Ein Alarm
  ertönt‘ auf allen Satelliten.“
- „Wenn zwischen 23 und 6 Uhr ein Hund eine Weile bellt, schalte das Licht im
  Garten ein.“

### Warten und Verzögerungen

- „Wenn die Türklingel gedrückt wird, sag ‚Es ist jemand an der Tür‘ auf allen
  Satelliten, höchstens alle 5 Minuten.“ (Türklingel am KNX)
- „Wenn das Licht im Bad angeht, schalte 2 Minuten später den Lüfter ein, aber
  nicht, wenn das Licht bis dahin wieder aus ist.“
- „Schalte das Licht auf der Terrasse ein, warte 10 Minuten und schalte es
  dann aus.“

### Für Installateure (Gruppenadressen)

- „Wenn die Gruppenadresse 1/5/4 den Wert 1 erhält, schalte das Licht im Büro
  ein.“
- „Wenn 3/1/10 über 800 steigt, schließe alle Rollläden.“

## Deine Routinen verwalten

Frag den Chat in Deinen eigenen Worten:

- „Welche Routinen habe ich?“
- „Zeig mir die Routine ‚Rollläden morgens‘.“
- „Ändere die Morgen-Routine auf 7:15 Uhr.“
- „Pausiere die Sonnenuntergangs-Routine, solange wir im Urlaub sind.“ /
  „Setze sie fort.“
- „Lösche die Routine ‚Filmabend‘.“

Eine gelöschte Routine ist endgültig weg: Der Maestro behält keine Kopie. Um
sie wieder zu haben, beschreibe sie noch einmal.

Eine Änderung durchläuft dieselbe Vorschau und dasselbe „Ja“ wie eine neue
Routine.

## Hinweise in der Vorschau

- **Andere Automationen an denselben Geräten**: zum Beispiel eine Super Scene,
  die dieselben Lichter schaltet. Beide laufen weiter; der Hinweis sagt Dir,
  dass sie sich begegnen können. Eine Super Scene, die auf „Never“ steht,
  zählt nicht.
- **Eine Routine, die nach einer Antwort nur spricht**: Schreib den Text in
  die Frage selbst (eine Routine).
- **Eine feste Wartezeit nach dem Aktivierungswort**: Die Vorschau schlägt vor,
  stattdessen bis zum Ende des Gesprächs zu warten, denn eine längere Frage
  dauert länger als die feste Zeit. Sie weist auch darauf hin, wenn die Routine
  sprechen würde, während Du gerade den Befehl sagen willst.
- **Noch nichts sagt den Zähler an**, oder noch nichts zählt ihn: Die zweite von
  zwei zusammengehörenden Routinen fehlt noch. Speicherst Du beide, ist alles in
  Ordnung.
- **Noch nichts stellt das Gerät zurück**, oder noch nichts merkt sich den Wert:
  Die zweite von zwei zusammengehörenden Routinen fehlt noch. Speicherst Du
  beide, ist alles in Ordnung.
- **Kein Licht meldet seinen Zustand** oder **die Lichter sagen nicht, ob sie an sind**: Eine
  Routine auf ein beliebiges Licht eines Raums kann hier nicht laufen und wird nicht gespeichert.
  Sie braucht ein all-KNX-Gateway und aragon-maestro 2.16.0 oder neuer.
- **Lichter ohne Statusadresse** (für Installateure): Sie werden nur gesehen, wenn sie über ihre
  eigene Gruppenadresse geschaltet werden, nicht über eine Zentralfunktion oder eine Szene. Trage
  die Statusadresse in die KNX-Geräteliste ein.
- **KNX ist nicht verbunden**: Eine Routine auf eine Gruppenadresse oder auf die Lichter eines Raums läuft erst, wenn KNX
  verbunden ist. Mit einem Gateway, das nicht all-KNX ist, richte zuerst die
  KNX-Schnittstelle ein, siehe [Was Du brauchst](#was-du-brauchst).
- **Eine ältere Voice Application**: Das Warten bis zum Ende des Gesprächs
  dauert dann immer die volle Zeit. Aktualisiere sie auf der Maestro-Seite.
- **Ein Satz an die KI, während AI Boost aus ist**: Es würden nur die eigenen
  Befehle des Maestro funktionieren.
- **Eine Frage nicht in der zu Hause gesprochenen Sprache**: Sie wird mit der
  Stimme dieser Sprache gelesen; schreib sie in dieser Sprache.
- **Keine Stimme für die Sprache eines gesprochenen Textes**: siehe „Deine
  Sprache“ oben.
- **„Alle Satelliten“**: Die Routine spricht auf den Satelliten, die beim
  Speichern bekannt sind; ein später hinzugefügter Satellit ist erst dabei,
  wenn Du die Routine änderst.
- **Ein Satellit oder Gerät, das der Maestro nicht kennt**: Die Routine wird
  erst gespeichert, wenn das behoben ist. Prüfe den Namen auf der Maestro-Seite.
- **Ein Befehl, den der Maestro nur teilweise versteht**: Der Chat formuliert
  ihn um und prüft erneut. Er speichert nur Befehle, die der Maestro
  vollständig versteht.

## Eingebaute Sicherheit

- **Vorschau und Ja**: Nichts wird ohne Deine Antwort auf die Vorschau
  gespeichert.
- **Kein Echo**: 10 Sekunden nach dem Handeln ignoriert eine Routine
  Änderungen an den Geräten, die sie selbst geschaltet hat, damit sie sich
  nicht selbst wieder startet.
- **Sicherung**: Eine Routine, die mehr als 10-mal innerhalb von 10 Minuten
  läuft (zum Beispiel zwei Routinen, die sich gegenseitig starten), wird
  pausiert. Der Chat zeigt sie als pausiert; „Setze die Routine ... fort“
  startet sie wieder, nachdem Du die Ursache behoben hast.
- **Nur, was der Maestro kennt**: Routinen verwenden Deine eingerichteten
  Räume, Geräte und Satelliten und Befehle, die der Maestro versteht.

## Noch nicht möglich

- Mehr als ein Auslöser in einer Routine: Erstelle zwei Routinen.
- Wettervorhersagen und Feiertage als Auslöser oder Bedingungen. Eine Routine
  kann die Vorhersage vorlesen (siehe [Das Wetter, eine Suche oder die Nachrichten](#das-wetter-eine-suche-oder-die-nachrichten)).
- Super Scenes oder ältere, mit ha-rules erstellte Regeln ändern. Eine Routine
  kann eine Super Scene über ihren Sprachbefehl starten.
- Berichte per E-Mail über das Haus, zum Beispiel Energieverbrauch oder Temperaturen.

Der Chat sagt es Dir, wenn Du etwas verlangst, was eine Routine nicht kann,
statt etwas Ähnliches zu bauen.

## Gut zu wissen

- **Wo Routinen liegen**: Jede Routine ist ein Reiter namens „Routine: ...“ im
  Node-RED des Maestro. Ändere Routinen über den Chat, nicht in Node-RED: Einen
  von Hand geänderten Reiter aktualisiert der Chat nicht mehr. Wenn der
  Node-RED-Editor offen ist, während eine Routine gespeichert wird, lade ihn
  neu, bevor Du selbst etwas einspielst.
- **Updates**: Wenn ein Aragon-Update die Bausteine der Routinen verbessert,
  werden Deine Routinen automatisch aus dem neu gebaut, dem Du zugestimmt hast.
  Sie kommen auch von selbst zurück, nachdem die Aragon-Flows neu installiert
  wurden.
- **Kosten**: Routinen erstellen und ändern verwendet AI Boost, wie jede
  Chat-Nachricht. Eine Routine auszuführen nutzt AI Boost nicht.
- **Der Chat ohne Routinen**: Öffne **MCP-Server**, schalte **Aragon
  Routines** aus und starte ein **Neues Gespräch**. Wenn Du den Chat über die
  Maestro-Seite öffnest, ist es wieder eingeschaltet.
