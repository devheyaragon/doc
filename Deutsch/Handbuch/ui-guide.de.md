# Aragon Maestro: Anleitung zur Benutzeroberfläche

Diese Anleitung erklärt die Webseite des Maestro: was jede Seite und jede
Karte macht und wo Du sie findest. Sie ist für Dich geschrieben und für
KI-Assistenten, die Fragen zu Aragon beantworten. Die **fett** geschriebenen
Namen sind die Wörter, die auf der deutschen Seite stehen; die Seite gibt es
auch auf Englisch und Französisch.

Sie beschreibt die Seite ab Aragon Maestro 2.15.1, mit dem Menü links. Sieht
Deine Seite anders aus, aktualisiere zuerst Aragon: Menü **SYSTEM** → **Über &
Updates**, dann die Schaltfläche für das Update in der ersten Zeile.

## Die Seite öffnen

| Wo Du bist | Was Du öffnest |
| ------------- | ------------------------------ |
| Zu Hause | Gib im Browser `find.heyaragon.com` ein und trage Dein Netzwerk ein (zum Beispiel `192.168.1.`). Die Suche zeigt den Maestro; klicke ihn an. Du kannst auch direkt die IP-Adresse des Maestro eingeben. |
| Unterwegs | Wenn der Fernzugriff eingerichtet ist (Seite **Fernzugriff**), öffne die Tailscale-Adresse des Maestro. |

## Wie die Seite aufgebaut ist

Das Menü links hat zwölf Einträge. Jeder öffnet eine Seite mit einer oder
mehreren Karten. Mit der Zurück-Taste des Browsers kommst Du zur Seite davor.

- **Am Computer** klappt die Menütaste oben links das Menü auf Symbole zusammen.
  Der Browser merkt sich das.
- **Am Handy** ist das Menü ausgeblendet. Die Menütaste öffnet es.

Die Zeile oben ist auf jeder Seite gleich:

| Oben rechts | Was es macht |
| ------------- | ------------------------------ |
| **Aragon KI-Chat** | Öffnet den Aragon KI-Chat in einem neuen Fenster. |
| **EN**, **DE**, **FR** | Die Sprache dieser Seite. Die Sprache, in der Du mit Aragon sprichst, ist davon unabhängig, siehe [Spracherkennung](#spracherkennung). |
| **Abmelden** | Beendet Deine Sitzung in diesem Browser. |

Solange der Maestro beschäftigt ist, zum Beispiel neue Wörter lernt, steht das
auf jeder Seite in einer Zeile darunter. Ein Pfeil (↗) auf einer Schaltfläche
bedeutet, dass sie ein neues Fenster öffnet.

## Das Menü

| Gruppe | Seite | Was Du dort findest |
| ------------- | ------------- | ------------------------------ |
| | **Übersicht** | Der Zustand der wichtigsten Teile auf einen Blick |
| **Zuhause** | **Gateway und Geräte** | Verbindung zu Deinem Smart Home, neue Wörter, KNX-Schnittstelle, Gateway-Typ |
| | **Satelliten** | Satelliten und Geräuscherkennung |
| | **Standort und Uhrzeit** | Stadt, Zeitzone und Uhrzeit |
| **Sprache** | **Spracherkennung** | Was Aragon hört, Sprache der Sprachbefehle, Feineinstellung |
| | **Stimmen** | Stimme des Maestro, Stimme der zu Hause gesprochenen Sprache, Online-Stimme |
| **KI** | **AI Boost** | KI-Dienst im Internet, Websuche |
| | **KI-Assistenten** | Aragon KI-Chat, Talk to Home, Aragon Control MCP |
| **Automatisierung** | **Automatisierungen** | Routinen, Superszenen, Regeln, Anwesenheit |
| | **Alarme** | Alarme auf den Smartphones Deiner Kontakte, zum Beispiel wenn jemand um Hilfe ruft |
| **System** | **Fernzugriff** | Fernzugriff, Fern-Support |
| | **System** | Updates, Versionen, Netzwerk, Node-RED, Log-Dateien, Neustart |
| | **Hilfe** | Problembehebung, Sprachbefehle, Anleitungen, Installation, Privatsphäre |

## Übersicht

Jede Kachel zeigt den Zustand eines Teils und ist ein Link zu seinen
Einstellungen. Grün bedeutet: Es funktioniert. Gelb: Hier ist etwas zu tun oder
zu prüfen. Grau: ausgeschaltet oder nicht bekannt.

| Kachel | Gelb bedeutet |
| ------------- | ------------------------------ |
| **Gateway** | Es gibt keine Verbindung zum Gateway. |
| **KNX-Schnittstelle** | Der Maestro hat keine Verbindung zur KNX-Schnittstelle. Die Kachel gibt es nur, wenn die Schnittstelle eingeschaltet ist. |
| **Satelliten** | Es wurde kein Satellit gefunden, oder einer ist zu prüfen, zum Beispiel weil er keinen Raum hat. |
| **Standort** | Es ist kein Standort festgelegt, oder er muss noch geprüft werden. |
| **Sprache der Sprachbefehle** | Es ist nicht die Sprache dieser Seite. Das ist in Ordnung, wenn Du es so möchtest. |
| **Alarme** | Alarme sind eingeschaltet, können aber nicht gesendet werden, die KNX-Sensoren haben keine Verbindung, oder noch niemand hat einen offenen Alarm bestätigt. |
| **Updates** | Eine neue Version ist verfügbar. |

## Gateway und Geräte

- **Gateway Konfiguration**: der Dialog für Dein Smart-Home-Gateway mit seiner
  IP-Adresse (gefundene Gateways werden aufgelistet), Benutzername und Passwort,
  wo nötig, und dem Status der Verbindung. Nach einer Änderung kann es bis zu
  zwei Minuten dauern.
- **Trainieren neuer Wörter**: bringt Aragon die Namen Deiner Räume, Geräte und Szenen
  bei. Starte es, nachdem Du im Gateway einen Raum oder ein Gerät hinzugefügt
  oder umbenannt hast. Es dauert ein bis zwei Minuten. SONOS-Favoriten können
  dazugenommen werden.
- **KNX-Schnittstelle**: eine zweite Verbindung neben Deinem Gateway, direkt zu KNX, siehe
  [unten](#knx-schnittstelle). Mit einem reinen KNX-Gateway (all-KNX) gibt es die Karte
  nicht: Es ist selbst mit KNX verbunden.
- **Typ ändern**: wechselt zu einem anderen Gateway-Typ.
- **Einstellungen vergessen**: löscht die Einstellungen aller Gateways (Adressen,
  Benutzernamen, Passwörter).

### KNX-Schnittstelle

Mit einem Gateway, das nicht all-KNX ist, zum Beispiel einem Jung SVS oder einem Gira X1,
kann der Maestro KNX zusätzlich direkt hören. Dann können

- KNX-Sensoren, zum Beispiel Wassersensoren, [Alarme](#alarme) auslösen und
- [Routinen](#automatisierungen) auf eine KNX-Gruppenadresse reagieren. Routinen, die auf
  ein Gerät oder auf ein beliebiges Licht eines Raums reagieren, brauchen ein reines
  KNX-Gateway (all-KNX).

Sprachbefehle laufen weiterhin über Dein Gateway.

Trage die IP-Adresse einer KNX-IP-Schnittstelle ein und schalte **Eine KNX-Schnittstelle
verwenden** ein. Es darf dieselbe Adresse wie die des Gateways sein, wenn das Gateway auch
eine KNX-IP-Schnittstelle ist. Nach einigen Sekunden steht der Status auf **Verbunden**.
Wenn nicht:

| Status | Was zu tun ist |
| ------------- | ------------------------------ |
| Nicht erreichbar | Prüfe die IP-Adresse und ob die Schnittstelle eingeschaltet ist. KNX Secure wird nicht unterstützt. |
| Keine freie Verbindung | Eine KNX-IP-Schnittstelle bedient nur wenige Geräte oder Programme gleichzeitig. Schließe eines davon, zum Beispiel die ETS, oder verwende eine andere Schnittstelle. |
| Der KNX-Dienst läuft nicht | Starte den Maestro neu. Bleibt es dabei, wende Dich an den Support. |

## Satelliten

1. Schließe den Satelliten an (PoE-Kabel, oder USB-Strom und Ethernet beim
   WL-Modell). Nach etwa einer Minute spielt er einen Ton.
2. Klicke auf **Satellitensuche**. Die Liste darunter zeigt die gefundenen
   Satelliten, jeden mit seinem Raum und seiner IP-Adresse. Eine gelbe Zeile
   sagt, was zu prüfen ist: Es ist kein Raum zugewiesen, ein anderer Satellit
   hat denselben Raum, der Raum ist nicht in der Raumliste des Gateways, oder
   der Satellit antwortet nicht.
3. Klicke neben einem Satelliten auf **Einstellungen**. Der Dialog
   **Satellit Einstellungen** öffnet sich.
4. **Geräuschidentifikation**: Wähle den Raum, in dem Geräusche erkannt
   werden (ein Raum). Dafür braucht es mindestens einen Satelliten, dessen **Wakeword
   System** auf zentralisiert steht.
   **Diagramme erkannter Geräusche** zeigt die erkannten Geräusche.

In **Satellit Einstellungen**:

| Einstellung oder Schaltfläche | Was sie macht |
| ------------- | ------------------------------ |
| **Raum** | Der Raum, in dem der Satellit steht. Jeder Satellit braucht einen eigenen Raum. |
| **Lautstärke** | Lautstärke des Satelliten. |
| **Wakeword** | Das Wort, das den Satelliten aufweckt. Wähle eines, dessen Sprache zur Sprache des Satelliten passt. |
| **Wakeword System**, **Wakeword Aussprache**, **Empfindlichkeit:** | Wie das Wakeword erkannt wird. |
| **Einzelgeräte-Antwort** | Nur der erste Satellit, der Dich gehört hat, antwortet. |
| **Ton bei Aktivierung abspielen** | Ein Piepton, wenn der Satellit aufwacht: Warte darauf, bevor Du sprichst. |
| **Keine visuelle Bestätigung** | Kein blaues Licht. |
| **Verwenden der DeepFilterNet-Rauschunterdrückung** | Besseres Verstehen in lauten Räumen. |
| **Wi-Fi** | Verbindet den Satelliten mit dem WLAN (nur 2,4 GHz). |
| **Öffne die App**, **Starte die App neu**, **Starte neu**, **Ausschalten** | Öffnet die eigene Seite des Satelliten, startet seine App neu, startet ihn neu oder schaltet ihn aus (zum Wiedereinschalten Kabel ab- und wieder anstecken). |
| **Aktualisierung** | Aktualisiert die Software des Satelliten (einige Minuten, nicht unterbrechen). |
| **Wakewords erhalten** | Lädt die verfügbaren Wakewords. |
| **Audio-Test**, **Testsignal ausgeben** | Nimmt 5 Sekunden auf und spielt sie ab, oder spielt einen Testton. |

## Standort und Uhrzeit

**Standort-Einstellungen**: die nächstgelegene größere Stadt. Sie wird für das
Wetter, für Sonnenaufgang und Sonnenuntergang und für Regeln und Routinen
verwendet. **Ändern** öffnet die Suche nach einer Stadt. Starte danach **Trainieren
neuer Wörter** (Seite [Gateway und Geräte](#gateway-und-geräte)): Dann versteht Aragon den
Namen der Stadt auch in „Wie ist das Wetter in ...?“

Einige Maestros wurden mit Valbonne, Frankreich als Standort ausgeliefert. Die
Seite fragt dann, ob das stimmt: Klicke auf **Ja, das stimmt** oder
ändere den Standort.

**Zeitzone und Uhrzeit**: zeigt Uhrzeit und Zeitzone. Mit **Ändern** stellst Du die
Zeitzone ein, und ob die Uhrzeit automatisch oder von Hand eingestellt wird.

## Spracherkennung

**Die zwei Sprachen.** Die Sprache der Seite und die Sprache der Sprachbefehle
sind unabhängig voneinander. Du kannst die Seite auf Englisch benutzen und
Deutsch sprechen. Nur was Du für Aragon schreibst, in Superszenen und Regeln,
muss in der Sprache der Sprachbefehle sein; die Seite sagt es Dir dort. Mit AI
Boost kannst Du Befehle auch in anderen Sprachen sprechen.

| Schaltfläche | Was sie macht |
| ------------- | ------------------------------ |
| **Sehen was verstanden wird** | Öffnet eine Seite, die zeigt, was Aragon gehört und wie es das verstanden hat. Hilfreich, wenn ein Befehl nicht ausgeführt wird. |
| **Trainieren neuer Wörter** | Bringt Aragon neue Namen bei, siehe [Gateway und Geräte](#gateway-und-geräte). |
| **Neustart der Sprachroutine** | Startet die Sprachanwendung neu, ohne den Maestro neu zu starten. Das Erste, was Du versuchen solltest, wenn die Sprachsteuerung nicht mehr reagiert. |
| **Sprache ändern** | Ändert die Sprache, in der Du mit Aragon sprichst: Englisch, Deutsch oder Französisch. Der Sprachassistent für diese Sprache wird installiert; Aragon reagiert einige Minuten lang nicht. |
| **Schnell oder gemächlich** | Legt fest, wie lange Aragon wartet, bis Du fertig gesprochen hast. Empfohlen: erfahren 0-1, durchschnittlich 1-3, Anfänger 2-4. |
| **Erkennung feinjustieren** | Legt fest, wie sicher die eingebaute Spracherkennung sein muss (Standard 0,95; niedriger ist schneller, höher ist genauer). Nicht in Gebrauch, solange **Immer AI Boost verwenden** eingeschaltet ist. |

## Stimmen

- **Stimme des Maestro**: Die Schaltfläche **Stimme** öffnet den Dialog, in dem
  Du die Stimme wählst und mit einem eigenen Text ausprobierst. Gesprochene
  Antworten können auch über den SONOS-Lautsprecher im selben Raum kommen.
- **Stimme der zu Hause gesprochenen Sprache**: für ein Zuhause, in dem eine
  andere Sprache als die des Maestro gesprochen wird. Sie braucht AI Boost; dort
  wählst Du diese Sprache. Hier installierst, wählst und testest Du die Stimme
  dafür.
- **ONLINE-STIMME**: eine natürliche Stimme von KugelAudio (jetzt elbic), nach Verbrauch
  bezahlt, mit Deinem eigenen API-Schlüssel. Alles, was der Maestro sagt, geht
  dann als Text an KugelAudio. **Verwenden** wählt eine Stimme für
  eine Sprache, **Testen** spielt sie ab.

## AI Boost

- **AI BOOST**: ein KI-Dienst im Internet (Scaleway, Paris), der
  Sprachbefehle versteht und beantwortet. **AI Boost verwenden** schaltet ihn
  ein. Er braucht einen API-Schlüssel Deines eigenen Scaleway-Kontos, siehe
  **Einrichtungsanleitung**.
- **Immer AI Boost verwenden**: Jeder Befehl geht an den KI-Dienst. Ohne diese
  Einstellung nur die Befehle, die der Maestro nicht selbst versteht.
- **Zu Hause gesprochene Sprache**: Sprich auch eine andere Sprache als Englisch,
  Deutsch oder Französisch und bekomme die Antworten in dieser Sprache. Die
  Stimme für diese Sprache ist auf der Seite **Stimmen**.
- **WEBSUCHE**: Suchen im Internet über Mojeek, nach Verbrauch bezahlt,
  mit Deinem eigenen API-Schlüssel.

## KI-Assistenten

- **KI-Chat öffnen**: Fragen stellen, das Zuhause steuern, Routinen
  einrichten oder den Maestro prüfen lassen. Alles außer den Fragen braucht AI
  Boost.
- **Talk to Home**: eine Seite, auf der Du einen Befehl tippst oder sprichst. Sie
  zeigt, wie der Befehl verstanden wurde. Die Spracheingabe funktioniert in
  Chrome, Safari und Samsung Internet.
- **ARAGON CONTROL MCP**: lässt einen KI-Assistenten von außen, wie
  Claude, ChatGPT oder Mistral Vibe, Dein Zuhause steuern. Es braucht den
  Fernzugriff und ein **Besitzer-Passwort**, das Du auf der
  Anmeldeseite des Maestro eingibst (es ist nicht das Passwort Deines Claude-
  oder ChatGPT-Kontos). Die **Einrichtungsanleitung** erklärt jeden
  Schritt.

Um das Zuhause aus dem Aragon KI-Chat zu steuern, brauchst Du keine dieser
Einstellungen. Stoppe den Dienst aber nicht: Auch AI Boost und der Chat benutzen
ihn.

### Die Startseite des KI-Chats

Der Chat beginnt mit Beispielen für Dein Zuhause, mit den Namen Deiner Räume. Das
Folgende braucht aragon-ai 2.3.39 oder neuer.

- **Beispiele**: Ein Klick setzt eines in das Textfeld. Ändere es, wenn Du
  möchtest, und sende es dann ab. Die Beispiele passen zu der Schaltfläche, mit
  der Du den Chat geöffnet hast: Zuhause steuern, Routinen oder eine Prüfung.
- **Was kannst du?**: zeigt sofort, wobei der Chat Dir helfen kann.
- **Sprache**: Die Seite benutzt die **Zu Hause gesprochene Sprache** (Seite **AI
  Boost**), wenn es Arabisch, Dänisch, Deutsch, Englisch, Estnisch, Finnisch,
  Französisch, Isländisch, Italienisch, Lettisch, Litauisch, Niederländisch,
  Norwegisch, Polnisch, Schwedisch oder Spanisch ist, sonst die Sprache der
  Maestro-Seite. Ein Link unter den Beispielen wechselt zur anderen. Schreiben
  kannst Du immer in Deiner eigenen Sprache, egal was die Seite zeigt.
- **Gelber Hinweis**: Das Gateway hat keine Adresse oder ist nicht verbunden.
  **Prüfe meine Installation** setzt diese Frage in das Textfeld.
- **Schaltflächen für Antworten**: Fragt der Chat nach einem Raum, erscheinen
  Deine Räume als Schaltflächen über dem Textfeld. Nach der Vorschau einer
  Routine sind es **Ja, speichern** und **Nein, nicht speichern**. Ein Klick
  sendet die Antwort sofort.

Ohne AI Boost beantwortet der Chat nur Alltagsfragen, und seine Startseite ist auf
Deutsch, Englisch oder Französisch. Wenn AI Boost ausgeschaltet wurde, braucht
der Chat beim Öffnen ein paar Minuten, bis er bereit ist.

## Automatisierungen

Alles, was von selbst oder auf einen Satz hin geschieht:

| Karte | Wofür sie ist |
| -------------------- | ------------------------------ |
| **Routinen im KI-Chat** | Der empfohlene Weg, solange AI Boost eingeschaltet ist; nur dann wird die Karte angezeigt. Beschreibe in Deinen eigenen Worten, was wann geschehen soll, zum Beispiel „Schließe bei Sonnenuntergang die Rollläden im Wohnzimmer“ oder „Wenn in der Küche ein Licht angeht, spiele dort Musik“. |
| **SUPER SZENEN** | Guten Morgen, Gute Nacht, Ich bin zu Hause, Ich verlasse das Haus: mehrere Befehle mit einem Satz. |
| **AUTOMATIONS-REGELN** | Zeitgesteuerte Regeln in normaler Sprache. |
| **Anwesenheitsüberwachung** | Öffnet die Seite der Anwesenheitsüberwachung. |

Superszenen und Regeln funktionieren weiter, wenn Du Routinen verwendest.

**Superszenen.** Jede der vier Schaltflächen öffnet einen Dialog. Trage bis zu drei
Sprachbefehle ein, die ausgeführt werden, wenn Du die Superszene sagst, und bei
Bedarf eine Bedingung, zum Beispiel Tag oder Nacht. **Superszenen zurücksetzen** holt
die ursprünglichen Befehle aller vier zurück.

**Regeln.** **Regeln verwalten** öffnet die Liste. Füge eine Regel hinzu, tippe sie in
normaler Sprache ein (zum Beispiel „Schließe alle Rollläden um 22 Uhr am
Wochenende“), prüfe sie und speichere sie. Regeln wiederholen sich; es sind keine
einmaligen Aktionen. Regeln bei Sonnenaufgang oder Sonnenuntergang brauchen den
[Standort](#standort-und-uhrzeit).

## Alarme

Der Alarmdienst sendet Alarme über die App Pushover auf die Smartphones der Personen,
die Du auswählst. Ein Notfall ertönt immer wieder, bis jemand ihn bestätigt. Der
Dienst informiert Deine Kontakte. Er ruft nicht den Rettungsdienst, die Feuerwehr oder
die Polizei.

| Karte | Wofür sie ist |
| -------------------- | ------------------------------ |
| **Alarmdienst** | Der Status und der Schalter **Alarme senden**. **Einstellungen prüfen** fragt Pushover und Gmail und sendet nichts; **Testnachricht senden** und **Notfall testen** gehen an alle Kontakte. |
| **Kontakte** | Bis zu 10 Personen mit ihrem User Key von Pushover und, für Kopien, ihrer E-Mail-Adresse. Darunter: der Name des Zuhauses und die Sprache der Nachrichten. |
| **Konten** | Der API Token von Pushover für den Maestro und, für E-Mails, ein Gmail-Konto mit App-Passwort. Nach dem Speichern zeigt die Seite sie nie wieder an. Darunter: weitere E-Mail-Adressen, an die Routinen schreiben dürfen. |
| **Was einen Alarm auslöst** | Die Priorität jeder Alarmart: **Aus**, **Normal**, **Hoch** oder **Notfall**. Eine Änderung wird sofort gespeichert. |
| **KNX-Sensoren** | Sensoren, die einen Alarm auslösen, zum Beispiel Wassersensoren: Name, Gruppenadresse und Priorität. **Wert lesen** zeigt, was ein Sensor gerade meldet. Braucht ein reines KNX-Gateway (all-KNX) oder eine [KNX-Schnittstelle](#knx-schnittstelle). |
| **Letzte Alarme** | Die letzten zehn Alarme und wer sie bestätigt hat. |

Die [Anleitung zum Alarmdienst](../KI_Ressourcen/alarm-service-user-guide.de.md) erklärt
jeden Schritt, auch für Wassersensoren.

## Fernzugriff

- **FERNZUGRIFF**: den Maestro von überall über Tailscale erreichen (lege
  vorher ein kostenloses Tailscale-Konto an). **Fernzugriff aktivieren** startet ihn.
  Weitere Subnetze Deines Netzwerks kannst Du hinzufügen, zum Beispiel
  `192.168.9.0/24`.
- **FERN-SUPPORT**: lässt den Support oder einen eigenen
  KI-Assistenten den Maestro auf Probleme prüfen. Er kann nur lesen.
  **Für 48 Stunden einschalten** braucht das Besitzer-Passwort;
  **Jetzt ausschalten** beendet ihn sofort. Solange er eingeschaltet ist,
  zeigt das ein Hinweis auf jeder Seite an.

## System

Updates und alles, was den Maestro selbst betrifft:

| Karte | Was sie macht |
| ------------- | ------------------------------ |
| **Versionen und Updates** | Drei Teile, jeder mit eigener Schaltfläche: **Aragon** (die Software des Maestro), **Sprachanwendung** (was nach einem Befehl geschieht) und **Sprachassistent** (wie die Worte verstanden werden). Starte den Maestro während eines Updates nicht neu und schalte ihn nicht aus. Die Installation der Sprachanwendung ersetzt den Aragon-Tab in Node-RED: Sichere eigene Änderungen vorher. **Installierte Versionen** zeigt alle Versionen. |
| **Systemsoftware** | Betriebssystem, Node-RED und ZRAM (komprimierter Arbeitsspeicher). Nur wenn es ein Problem gibt oder der Support darum bittet. |
| **Netzwerk** | Die IP-Adressen des Maestro, und wie Du diese Seite auf einem anderen Gerät öffnest. |
| **Node-RED** | Öffnet den Flow-Editor und das Dashboard, startet Node-RED neu oder setzt es zurück, setzt das Passwort zurück. |
| **Protokolle und Überwachung** | **Log-Dateien** lädt die Log-Dateien als eine ZIP-Datei herunter. **Netdata Dashboard** zeigt laufende Diagramme von Prozessor, Speicher und Netzwerk. |
| **Neustart und Abmelden** | **Neustarten Aragon** startet den Maestro nach einer Bestätigung neu; das dauert einige Minuten. **Ausschalten** fährt ihn herunter: Warte, bis die rote Betriebs-LED (PWR) ganz aus ist (bis zu 3 Minuten), bevor Du den Stecker ziehst. **Überall abmelden** beendet die Sitzungen in allen Browsern. |

## Hilfe

- **PROBLEMBEHEBUNG**: was Du der Reihe nach versuchst, wenn etwas nicht
  funktioniert oder Aragon Dich nicht versteht.
- **VERWENDEN**: wie Du mit Aragon sprichst (Wakeword, kurze Pause, dann der
  Befehl) und die Liste der Sprachbefehle mit kurzen Videos.
- **Anleitungen**: Aragons Anleitungen und Videos, auf dem Maestro gespeichert
  und jede Nacht aktualisiert.
- **Installation** und **Über Aragon**: den Maestro einrichten, und was zu
  Hause bleibt und was nicht.

## Wie mache ich ...?

| Aufgabe | Wo |
| ------------- | ------------------------------ |
| Den Maestro neu starten | **System** → **Neustarten Aragon**. Hängt nur die Sprachsteuerung, versuche zuerst **Spracherkennung** → **Neustart der Sprachroutine**. |
| Den Maestro ausschalten | **System** → **Ausschalten**; den Stecker erst ziehen, wenn die rote PWR-LED aus ist. |
| Das Wakeword eines Satelliten ändern | **Satelliten**: **Satellitensuche**, neben dem Satelliten **Einstellungen**, **Wakeword**. |
| Einen neuen Raum oder ein neues Gerät per Sprache steuern | Im Gateway benennen, dann **Gateway und Geräte** → **Trainieren neuer Wörter**. |
| Sehen, warum ein Befehl nicht verstanden wurde | **Spracherkennung** → **Sehen was verstanden wird**. |
| In einer anderen Sprache mit Aragon sprechen | **Spracherkennung** → **Sprache ändern**. Für andere Sprachen als Englisch, Deutsch und Französisch: **AI Boost** → **Zu Hause gesprochene Sprache**. |
| Die Sprache der Seite ändern | **EN**, **DE** oder **FR** oben rechts. |
| Die Stimme des Maestro ändern | **Stimmen** → **Stimme**. |
| Aragon aktualisieren | **System** → **Versionen und Updates**. |
| Den Gateway-Typ wechseln | **Gateway und Geräte** → **Typ ändern**. |
| Standort oder Zeitzone einstellen | **Standort und Uhrzeit**. |
| Die Log-Dateien holen | **System** → **Log-Dateien**. |
| Eine Automatisierung anlegen | Mit AI Boost: **Aragon KI-Chat** oben. Ohne: **Automatisierungen**. |
| Alarme auf dem Smartphone erhalten | **Alarme**, siehe [Anleitung zum Alarmdienst](../KI_Ressourcen/alarm-service-user-guide.de.md). |
| Einen Alarm von einem Wassersensor oder einem anderen KNX-Sensor erhalten | **Alarme** → **KNX-Sensoren** → **Sensor hinzufügen**. |
| Den Maestro neben einem anderen Gateway mit KNX verbinden | **Gateway und Geräte** → **KNX-Schnittstelle**. |
| Den Maestro von unterwegs erreichen | **Fernzugriff** → **Fernzugriff aktivieren**. |
| Das Zuhause per Chat steuern | **Aragon KI-Chat** oben (braucht AI Boost). |
| Sehen, was der Chat kann | **Aragon KI-Chat** → **Was kannst du?** |
| Die Startseite des Chats in meiner Sprache | **AI Boost** → **Zu Hause gesprochene Sprache**. |
| Das Zuhause aus Claude oder ChatGPT steuern | **KI-Assistenten** → **ARAGON CONTROL MCP** und dort die **Einrichtungsanleitung**. |
| Den Maestro vom Support oder einem KI-Assistenten prüfen lassen | **Fernzugriff** → **FERN-SUPPORT**. |
| Die Anleitungen finden | **Hilfe** → **Hilfe und Dokumentation**, oder doc.heyaragon.com. |
