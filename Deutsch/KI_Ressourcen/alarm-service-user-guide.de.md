# Aragon-Alarmdienst: Alarme auf dem Smartphone

Der Alarmdienst Deines Maestro sendet Alarme auf die Smartphones von Personen, die Du
auswählst, zum Beispiel wenn jemand um Hilfe ruft oder ein Wassersensor ein Leck
meldet. Ein Notfall ertönt immer wieder, bis jemand ihn bestätigt.

> **Bitte beachten:** Der Alarmdienst informiert Deine Kontakte. Er ruft **nicht** den
> Rettungsdienst, die Feuerwehr oder die Polizei, und er ersetzt keinen
> professionellen Hausnotruf. Er braucht zu Hause Strom und Internet und ein
> Smartphone mit Verbindung. Teste ihn regelmäßig.

## Inhalt

- [Was Du brauchst](#was-du-brauchst)
- [Was einen Alarm auslöst](#was-einen-alarm-auslöst)
- [Was bei einem Notfall geschieht](#was-bei-einem-notfall-geschieht)
- [Einrichten](#einrichten)
- [Alle Einstellungen](#alle-einstellungen)
- [Alarme und E-Mails aus Routinen](#alarme-und-e-mails-aus-routinen)
- [Wasser- und andere KNX-Sensoren](#wasser--und-andere-knx-sensoren)
- [Wenn etwas nicht funktioniert](#wenn-etwas-nicht-funktioniert)
- [Gut zu wissen](#gut-zu-wissen)

## Was Du brauchst

- **aragon-maestro 2.15.1** und **aragon-ai 2.3.32** oder neuer.
- **Pushover** auf dem Smartphone jeder Person, die alarmiert werden soll, und einen
  API Token: siehe [Pushover einrichten](pushover-setup-guide.de.md).
- Freiwillig, für E-Mails: ein Gmail-Konto mit App-Passwort, siehe
  [Gmail einrichten](gmail-setup-guide.de.md).
- Für Wasser- und andere KNX-Sensoren: ihre Gruppenadressen, die Dein Installateur im
  ETS-Projekt findet, siehe
  [Wasser- und andere KNX-Sensoren](#wasser--und-andere-knx-sensoren).

## Was einen Alarm auslöst

| Ereignis | Priorität am Anfang | Voraussetzung |
|--------|----|-------|
| **Hilferuf**: Jemand sagt „Hilfe“ und bestätigt es oder antwortet nicht | Notfall | Voice Application vom 19.12.2026 oder neuer |
| **KNX-Sensor**, zum Beispiel Wasser | Notfall | eine Verbindung zu KNX: ein reines KNX-Gateway (all-KNX) oder eine KNX-Schnittstelle neben einem anderen Gateway |
| **Abwesenheit**: lange keine Bewegung, obwohl Aktivität erwartet wurde | Hoch | Aktivitätsüberwachung auf dem Maestro eingerichtet |
| **Routine** mit einem Alarm | wie in der Routine, sonst Hoch | AI Boost zum Erstellen der Routine |
| **Ungewöhnliches Geräusch** | Aus | Geräuscherkennung |

Die Priorität bestimmt, wie deutlich der Alarm ist:

| Priorität | Auf dem Smartphone |
|---|---------|
| **Normal** | eine Nachricht; ohne Ton während der Ruhezeit, die in Pushover eingestellt ist |
| **Hoch** | eine Nachricht mit Ton, auch während der Ruhezeit |
| **Notfall** | wiederholt sich, bis jemand bestätigt |
| **Aus** | kein Alarm |

Die Ruhezeit („Quiet Hours“) ist eine Einstellung in Pushover. Die Stummschaltung und
„Nicht stören“ des Smartphones sind etwas anderes: siehe
[Pushover einrichten, Schritt 3](pushover-setup-guide.de.md#schritt-3-einen-notfall-auch-nachts-hören).

## Was bei einem Notfall geschieht

1. Alle Kontakte mit Pushover erhalten den Alarm gleichzeitig.
2. Er ertönt immer wieder, bis jemand ihn bestätigt, mit der Zeit seltener:

   | Zeit seit dem Beginn | Ertönt alle |
   |---|---|
   | erste 15 Minuten | 1 Minute |
   | bis 45 Minuten | 2 Minuten |
   | bis 1 Stunde 30 | 3 Minuten |
   | bis etwa 6 Stunden | 5 Minuten |

3. Zum Bestätigen öffne die Nachricht in Pushover und tippe auf **Acknowledge**. Dann
   endet der Alarm bei allen, und die anderen erhalten die Nachricht „Bestätigt von
   Anna.“
4. Bestätigt innerhalb von etwa 6 Stunden niemand, endet der Alarm.

**Bestätige nur, wenn Du Dich darum kümmerst.** Danach wird niemand mehr gerufen.

Bei einem langen Alarm zeigt Pushover bis zu fünf Nachrichten für denselben Alarm.
Bestätige die neueste.

Wenn E-Mail eingerichtet ist, erhalten Kontakte mit E-Mail-Adresse am Anfang eine Kopie
und eine zweite E-Mail, wenn der Alarm bestätigt wurde oder niemand ihn bestätigt hat.
Per E-Mail lässt sich ein Alarm nicht bestätigen.

## Einrichten

Öffne die Webseite Deines Maestro und wähle im Menü **Alarme**.

### Schritt 1: Deine Einstellungen eintragen

1. **Konten, API Token von Pushover:** Trage den Token ein und klicke auf **Speichern**.
2. **Kontakte, Kontakt hinzufügen:** der Name, der User Key von Pushover und, wenn Du
   möchtest, eine E-Mail-Adresse. Wiederhole das für jede Person.
3. **Die Nachrichten:** der Name Deines Zuhauses und die Sprache der Alarme, dann
   **Speichern**.
4. Nur für E-Mails, **Konten, Gmail für E-Mails:** die Gmail-Adresse und das App-Passwort,
   dann **Speichern**.

Die Seite zeigt den Token, die User Keys und das App-Passwort nie wieder an, sondern nur,
dass sie gesetzt sind. Um einen Kontakt später zu ändern, klicke auf **Bearbeiten**; lass
das Feld für den User Key leer, um den Key zu behalten.

### Schritt 2: Einschalten und prüfen

1. Schalte **Alarme senden** ein. Nach einigen Sekunden steht im Status „Ein,
   Smartphones: 2“.
2. Klicke auf **Einstellungen prüfen**. Dabei wird nichts gesendet. Jede Zeile sollte
   grün sein:

   - Anna: OK, Geräte: annas-phone
   - Ben: OK, Geräte: pixel
   - Gmail: OK

Mache diese Prüfung jedes Mal, wenn Du etwas änderst.

### Schritt 3: Testen

Sag Deinen Kontakten vorher Bescheid: **Ein Test geht an alle.**

1. Schalte ein Smartphone stumm, so wie es nachts wäre.
2. Klicke auf **Notfall testen** und bestätige.
3. Die Smartphones zeigen „Testalarm“. Warte eine Minute: Er ertönt noch einmal.
4. Bestätige ihn auf einem Smartphone. Die anderen erhalten „Bestätigt von ...“.
5. Sieh auf der Seite unter **Letzte Alarme** nach: „Bestätigt von“ und der Name.

**Testnachricht senden** sendet eine einzelne normale Nachricht, zum Beispiel nachdem Du
einen Kontakt hinzugefügt hast.

Wiederhole den Test von Zeit zu Zeit und wenn jemand ein neues Smartphone hat.

## Alle Einstellungen

| Auf der Seite | Bedeutung |
|---|------------|
| **Alarme senden** | Aus: Der Dienst sendet nichts, auch keine E-Mails aus Routinen. Ein Alarm, der schon offen ist, läuft weiter, bis jemand ihn bestätigt |
| **Kontakte** | bis zu 10 Personen. Der Name erscheint beim Bestätigen, der User Key ist für Alarme auf dem Smartphone, die E-Mail-Adresse für Kopien. Ein Kontakt braucht mindestens eines der beiden |
| **Name des Zuhauses** | steht am Anfang jedes Titels, nützlich bei mehr als einem Zuhause. Kann leer bleiben |
| **Sprache der Nachrichten** | Englisch, Deutsch oder Französisch. Sie ist unabhängig von der Sprache der Seite |
| **API Token von Pushover** | weist Deinen Maestro als Absender aus. Einer für das Zuhause |
| **Gmail für E-Mails** | das Konto, das die Kopien der Alarme und die E-Mails aus Routinen sendet. Kann leer bleiben |
| **E-Mails aus Routinen** | weitere E-Mail-Adressen, an die Routinen schreiben dürfen, bis zu 10, durch Kommas getrennt. Sie erhalten keine Alarme. Kann leer bleiben |
| **KNX-Sensoren** | siehe [Wasser- und andere KNX-Sensoren](#wasser--und-andere-knx-sensoren) |
| **Was einen Alarm auslöst** | die Priorität jeder Alarmart, siehe [Was einen Alarm auslöst](#was-einen-alarm-auslöst). **Routine** ist ein Alarm einer Routine, die keine Priorität nennt. Eine Änderung wird sofort gespeichert |

Mindestens ein Kontakt braucht einen User Key. E-Mail allein löst keinen Alarm auf
einem Smartphone aus, und niemand könnte ihn bestätigen.

Verwende den eigenen User Key jeder Person, nicht den Key einer Pushover-Gruppe: Dann
siehst Du, wer bestätigt hat.

## Alarme und E-Mails aus Routinen

Im Aragon-Chat kannst Du Routinen erstellen, die einen Alarm oder eine E-Mail senden:

- „Wenn die Gefriertruhe im Keller 30 Minuten lang über -10 Grad liegt, sende einen Alarm
  ‚Die Gefriertruhe wird warm‘.“
- „Sende jeden Tag um 6 Uhr eine E-Mail an anna@example.com mit einem Bericht über
  Probleme des Aragon-Systems.“

Ein Alarm geht an alle Kontakte. Eine E-Mail geht nur an die E-Mail-Adresse eines
Kontakts oder an eine Adresse, die Du unter **Konten**, **E-Mails aus Routinen**
eingetragen hast. Mehr Beispiele: [Aragon Routines](routines-user-guide.de.md#alarme-aufs-smartphone).

- Dieselbe Routine löst innerhalb von 10 Minuten keinen zweiten Alarm aus.
- Routinen können bis zu 10 E-Mails pro Stunde senden.

## Wasser- und andere KNX-Sensoren

Ein KNX-Sensor kann auf zwei Arten einen Alarm auslösen. Verwende für jeden Sensor nur
eine davon, sonst kommt jeder Alarm doppelt.

- **Die Seite Alarme**, Karte **KNX-Sensoren**. Das ist sicherer: So wird auch ein Leck
  bemerkt, das während eines Neustarts des Maestro begonnen hat.
- **Eine Routine** (siehe oben), wenn Aragon den Sensor aus einem reinen KNX-Gateway
  (all-KNX) kennt. Verwende sie, wenn der Alarm noch von etwas anderem abhängt, zum
  Beispiel nur nachts.

### Die Verbindung zu KNX

Mit einem reinen KNX-Gateway (all-KNX) ist die Verbindung schon da. Mit jedem anderen
Gateway braucht der Maestro daneben eine **KNX-Schnittstelle**: Öffne **Gateway und
Geräte**, trage unter **KNX-Schnittstelle** die IP-Adresse einer KNX-IP-Schnittstelle ein
und schalte sie ein. Der Status sollte **Verbunden** sein. KNX Secure wird nicht
unterstützt.

### Einen Sensor hinzufügen

1. Öffne **Alarme** und klicke unter **KNX-Sensoren** auf **Sensor hinzufügen**.
2. **Name:** Er steht im Alarm, zum Beispiel „Wassersensor Keller meldet einen Alarm.“
3. **Gruppenadresse:** die Adresse, auf der der Sensor meldet, zum Beispiel 4/1/12. Es muss
   eine Adresse mit Ein/Aus-Werten sein.
4. Klicke auf **Wert lesen**, solange der Sensor trocken (oder ruhig) ist, und vergleiche:

   | Antwort | Bedeutung |
   |----|-------|
   | „Kein Alarm.“ | richtig |
   | „Das würde jetzt einen Alarm auslösen.“ | der Sensor arbeitet umgekehrt: Wähle **0 (invertiert)** unter **Der Sensor meldet einen Alarm mit** |
   | „Diese Adresse hat keine Ein/Aus-Werte.“ | es ist eine andere Adresse des Sensors, zum Beispiel für seine Temperatur |
   | „Keine Antwort.“ | die Adresse ist falsch, oder der Sensor lässt sich nicht lesen: Dein Installateur kann in der ETS das Lesen-Flag setzen. Du kannst trotzdem speichern, dann wird ein Leck, das während eines Neustarts begonnen hat, aber erst bemerkt, wenn der Sensor wieder sendet |

5. **Priorität:** **Notfall** wiederholt sich, bis jemand bestätigt.
6. Klicke auf **Speichern**. Das gilt sofort: Ein Sensor, der in diesem Moment einen Alarm
   meldet, löst ihn gleich aus.

Bis zu 30 Sensoren sind möglich.

### Was geschieht

Ein Sensor löst einen Alarm aus, bis er wieder im Normalzustand ist. Ein unbestätigter
Alarm endet nicht, wenn der Sensor wieder normal meldet: Jemand sollte nachsehen.

Ist die Verbindung zu KNX unterbrochen, können die Sensoren keinen Alarm auslösen. Die
Seite **Alarme** weist dann darauf hin, und die Kachel **Alarme** in der **Übersicht** ist
gelb. Deine Kontakte erhalten darüber keine Nachricht.

Teste jeden Sensor wirklich, zum Beispiel mit einem feuchten Tuch am Wassersensor.

## Wenn etwas nicht funktioniert

Sieh Dir oben auf der Seite **Alarme** den Status an und klicke auf **Einstellungen
prüfen**. Die Kachel **Alarme** in der **Übersicht** zeigt denselben Status: Sie ist gelb,
wenn Alarme eingeschaltet sind, aber nicht gesendet werden können, oder wenn noch niemand
einen offenen Alarm bestätigt hat.

| Was Du siehst | Was Du tun kannst |
|------|---------|
| „Keine Alarme auf den Smartphones: Der API Token von Pushover fehlt“ oder „... Kein Kontakt hat einen User Key“ | trage sie ein |
| „Pushover lehnt den User Key ab ...“ neben einem Kontakt | der User Key ist falsch, oder die Person hat kein aktives Gerät in Pushover |
| „Pushover lehnt den API Token ab“ | trage den API Token noch einmal ein. Er steht auf der Seite Deiner Anwendung auf pushover.net, der User Key ist ein anderer Code |
| „Google lehnt die Adresse oder das App-Passwort ab“ | erstelle ein neues App-Passwort. Es gilt nicht mehr, wenn das Google-Passwort geändert wurde |
| „Alarme werden gesendet, E-Mails aber nicht“ | prüfe die Einstellungen von Gmail |
| „KNX ist nicht verbunden: Die KNX-Sensoren können keinen Alarm auslösen“ | sieh unter **Gateway und Geräte** nach der KNX-Schnittstelle, mit einem reinen KNX-Gateway nach dem Gateway. Die Warnung verschwindet von selbst, meist innerhalb einer Minute, nachdem KNX wieder da ist |
| „Der Alarmdienst läuft nicht“ | starte den Maestro neu. Bleibt es dabei, wende Dich an den Support |
| „Die Einstellungsdatei auf dem Maestro hat einen Fehler“ | die Datei wurde von Hand geändert: Bitte Deinen Installateur, sie zu korrigieren |
| Alles OK, aber das Smartphone bleibt stumm | siehe [Pushover einrichten, Schritt 3](pushover-setup-guide.de.md#schritt-3-einen-notfall-auch-nachts-hören) |
| Alles OK, aber es kommt gar keine Nachricht | prüfe in Pushover, ob das Smartphone aktiv ist und die Testzeit nicht abgelaufen ist |
| Jeder Alarm kommt doppelt | Deine Pushover-Codes stehen auch im Node-RED-Flow (Tab HOOKS, Knoten „Token & Key“): Entferne sie dort. Oder ein Sensor steht in einer Routine und unter **KNX-Sensoren**: Behalte nur eines davon |
| Die E-Mail kommt nicht an | sieh im Spam-Ordner nach |

Auch der Systembericht im Aragon-Chat zeigt, wenn mit dem Alarmdienst oder der
KNX-Schnittstelle etwas nicht stimmt („Ist mit dem Maestro alles in Ordnung?“). Kommt Dein täglicher Bericht per E-Mail nicht
mehr, frage dort nach.

## Gut zu wissen

- **Kein Internet zu Hause:** Der Maestro versucht es einen Tag lang weiter. Die Nachricht
  zeigt, wann das Ereignis war, nicht nur, wann sie ankam.
- **Neustart des Maestro:** Ein offener Alarm läuft danach weiter.
- **Ein Sensor, der defekt ist oder keine Verbindung hat, löst keinen Alarm aus.**
- **Deine Daten:** Der Name des Zuhauses, der Raum und das Ereignis laufen über Pushover,
  bei E-Mail über Google. Sag Deinen Kontakten, dass Du ihre Daten eingetragen hast.
- **Deine Codes** stehen auf dem Maestro in einer Datei, die nur root lesen kann.
- **Ausschalten:** Schalte **Alarme senden** aus.
