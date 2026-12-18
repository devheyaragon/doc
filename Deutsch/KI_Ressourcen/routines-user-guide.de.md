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

## Was Du brauchst

- **AI Boost eingerichtet und eingeschaltet** auf Deinem Maestro. Falls Du es noch nicht eingerichtet hast, siehe [AI Boost einrichten](cloud-ai-server-setup-guide.de.md).
- **Deine Räume, Geräte und Satelliten eingerichtet** auf der Maestro-Seite.
  Eine Routine kann nur verwenden, was der Maestro kennt.
- Für Routinen, die auf **Geräte oder KNX-Werte** reagieren (ein Licht wird
  geschaltet, eine Temperatur, ein Fensterkontakt): ein reines KNX-Gateway
  (all-KNX) mit dem Aragon-KNX-Dienst. Routinen, die zu einer Uhrzeit, bei
  Sonnenaufgang oder -untergang oder auf einen gesprochenen Satz laufen,
  funktionieren mit jedem Gateway.

## Eine Routine erstellen

1. Öffne den Chat über das Maestro-Menü. **Aragon Routines** ist in jedem
   neuen Gespräch schon eingeschaltet.
2. Beschreibe, was wann und wo passieren soll. Nenne Raum, Gerät und
   Satellit so, wie sie auf der Maestro-Seite heißen.
3. Der Chat liest Deine Räume, Geräte und Satelliten, prüft jeden Befehl mit
   dem Maestro und zeigt Dir eine **Vorschau**: wann die Routine läuft, was
   sie tut, und eventuelle Hinweise.
4. Lies die Vorschau. Wenn etwas nicht stimmt, sag es („mach 7 Uhr daraus“,
   „nur an Werktagen“). Der Chat ändert die Routine und zeigt eine neue
   Vorschau.
5. Wenn alles stimmt, antworte mit **Ja**, in jeder Sprache („ja“, „yes“,
   „oui“, „sí“ ...). Erst dann wird die Routine gespeichert, und sie ist sofort
   aktiv.

Der Chat speichert eine Routine nie in derselben Antwort wie ihre Vorschau:
Du siehst immer zuerst die Vorschau.

### Deine Sprache

Du kannst in jeder Sprache schreiben, die AI Boost unterstützt. Der Chat
antwortet in Deiner Sprache. Befehle, die die Routine an den Maestro schickt,
werden in die Sprache des Maestro übersetzt und geprüft, bevor die Routine
gespeichert wird.

Texte, die die Routine **spricht**, behalten Deine eigenen Worte. Sie werden
mit der Stimme für diese Sprache gesprochen, wenn der Maestro eine hat: die
eigenen Stimmen des Maestro (Englisch, Deutsch, Französisch) und die Stimme
der zu Hause gesprochenen Sprache (eingestellt im Abschnitt AI Boost). Gibt
es für die Sprache des Textes keine Stimme, weist die Vorschau darauf hin, und
der Text würde mit der englischen Stimme gelesen. Du kannst den Text dann in
einer Sprache schreiben, für die es eine Stimme gibt, oder diese Sprache als
zu Hause gesprochene Sprache einstellen.

## Woraus eine Routine besteht

Jede Routine hat:

| Teil | Was es ist | Beispiele |
| --- | --- | --- |
| **Ein Auslöser** | Was sie startet | eine Uhrzeit (jede Woche oder an Daten, die Du nennst), Sonnenaufgang oder -untergang, ein Gerät ändert sich, ein Wert überschreitet eine Schwelle, ein gesprochener Satz |
| **Bedingungen** (optional) | Was beim Start außerdem gelten muss | nur zwischen 22 und 6 Uhr; nur wenn der Rollladen offen ist |
| **Optionen** (optional) | Wie sie läuft | erst 10 Minuten warten; höchstens einmal am Tag; mindestens eine Stunde zwischen zwei Läufen |
| **Aktionen** (eine oder mehrere) | Was sie tut | ein Maestro-Befehl, eine gesprochene Nachricht, ein KNX-Wert, eine Wartezeit zwischen Aktionen |

## Beispiele nach Anwendungsfall

Die Beispiele verwenden Räume und Geräte wie „Wohnzimmer“ oder „Sofa“.
Verwende Deine eigenen Namen.

### 1. Zu einer Uhrzeit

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
erstellt der Chat zwei Routinen mit denselben Daten. Nach ihrem letzten Datum
ist die Routine beendet: Sie wird pausiert und in der Liste als beendet
angezeigt. Gib ihr neue Daten, um sie wieder zu nutzen, oder lösche sie.

### 2. Bei Sonnenaufgang, Sonnenuntergang, Morgendämmerung, Mittag oder Abenddämmerung

- „Schließe jeden Tag bei Sonnenuntergang die Rollläden im Wohnzimmer.“
- „30 Minuten nach Sonnenaufgang sag ‚Guten Morgen, Zeit aufzustehen‘ auf dem
  Satelliten im Schlafzimmer.“
- „Schalte 15 Minuten vor Sonnenuntergang das Gartenlicht ein.“
- „Öffne an Werktagen bei Sonnenaufgang die Rollläden in der Küche, aber nicht
  vor 6 Uhr und nicht nach 7:30 Uhr.“

Die Sonnenzeiten werden jeden Tag für den auf Deinem Maestro gespeicherten Ort
berechnet. „Nicht vor“ und „nicht nach“ halten eine Sonnen-Routine in den
Stunden, die Du willst, zum Beispiel im Sommer und im Winter.

### 3. Wenn sich ein Gerät ändert

- „Wenn das Licht Sofa im Wohnzimmer eingeschaltet wird, sag ‚Licht an‘ auf
  dem Satelliten im Wohnzimmer.“
- „Wenn der Rollladen im Büro herunterfährt, schalte die Schreibtischlampe aus.“
- „Wenn das Licht im Flur am Schalter eingeschaltet wird, schalte das Licht an
  der Treppe ein.“

„Am Schalter“ (von Hand geschaltet) heißt, dass die Routine nur auf den Taster
oder Schalter reagiert, nicht auf Sprachbefehle, Apps oder andere Automationen.
Ohne diesen Zusatz reagiert die Routine auf jede Änderung.

### 4. Wenn ein Wert eine Schwelle überschreitet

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

### 5. Wenn eine KNX-Gruppenadresse einen Wert erhält (für Installateure)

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

### 6. Auf einen eigenen gesprochenen Satz

- „Wenn ich ‚Filmabend‘ sage, schließe die Rollläden im Wohnzimmer und stelle
  das Licht Sofa auf 20 Prozent.“
- „Wenn jemand ‚Gute Nacht‘ sagt, schalte alle Lichter aus und sag ‚Schlaf
  gut‘ auf dem Satelliten, der es gehört hat.“

Sag den Satz als ganzen Satz, so wie Du ihn geschrieben hast. Ist der Satz
auch ein normaler Maestro-Befehl, führt der Maestro den Befehl aus, und die
Routine läuft zusätzlich. Eine gesprochene Antwort kann an den Satelliten
gehen, der den Satz gehört hat.

### 7. Nur wenn eine Bedingung gilt

- „Wenn die Haustür zwischen 22 und 6 Uhr aufgeht, schalte das Licht im Flur
  ein.“
- „Öffne um 8 Uhr die Rollläden im Schlafzimmer, aber nur, wenn der
  Fensterkontakt geschlossen ist.“

Alle Bedingungen müssen gelten, wenn der Auslöser eintritt.

### 8. Mit Verzögerung, einmal am Tag oder nicht zu oft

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

### 9. Was eine Routine tun kann

- **Jeder Maestro-Befehl**: Licht, Dimmer, Rollläden, Szenen, Heizung, Musik,
  so wie Du es dem Maestro sagen würdest. „Schalte überall das Licht aus“,
  „Stelle die Heizung im Büro auf 21 Grad“, „Starte die Szene Abend“.
- **Mehrere Aktionen nacheinander**: „Schließe die Rollläden, dann dimme das
  Licht auf 30 Prozent.“
- **Alle Räume außer einigen**: „Schließe die Rollläden in allen Räumen außer
  dem Schlafzimmer.“
- **Eine Nachricht sprechen**: auf einem Satelliten, auf dem Satelliten, der
  einen gesprochenen Satz gehört hat, oder auf allen Satelliten.
- **Einen KNX-Wert schreiben** an ein Gerät, über Gerät und Befehl. Direkt an
  eine Gruppenadresse zu schreiben ist nur in diesem Chat möglich, für
  Installateure.
- **Zwischen Aktionen warten**: „Schalte das Licht im Flur ein, warte 5
  Minuten, schalte es aus.“ Alle Wartezeiten einer Routine zusammen dauern
  höchstens eine Stunde. Startet der Maestro während einer Wartezeit neu, macht
  die Routine danach weiter. Der Chat selbst kann nicht warten: Bei „Schalte das
  Licht ein, warte 5 Sekunden, schalte es aus“ schaltet er das Licht ein und
  bietet für den Rest eine Routine an.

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
  dass sie sich begegnen können.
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
- Wettervorhersagen und Feiertage als Auslöser oder Bedingungen.
- Super Scenes oder ältere, mit ha-rules erstellte Regeln ändern. Eine Routine
  kann eine Super Scene über ihren Sprachbefehl starten.
- E-Mails oder Nachrichten an Smartphones senden.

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
- **Kosten**: Routinen erstellen und ändern verwendet AI Boost, wie jede
  Chat-Nachricht. Eine Routine auszuführen nutzt AI Boost nicht.
- **Der Chat ohne Routinen**: Öffne **MCP-Server**, schalte **Aragon
  Routines** aus und starte ein **Neues Gespräch**. Wenn Du den Chat über das
  Maestro-Menü öffnest, ist es wieder eingeschaltet.
