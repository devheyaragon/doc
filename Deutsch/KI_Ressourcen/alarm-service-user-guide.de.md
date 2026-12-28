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
- [Wasser- und andere KNX-Sensoren](#wasser--und-andere-knx-sensoren)
- [Alarme und E-Mails aus Routinen](#alarme-und-e-mails-aus-routinen)
- [Wenn etwas nicht funktioniert](#wenn-etwas-nicht-funktioniert)
- [Gut zu wissen](#gut-zu-wissen)

## Was Du brauchst

- **aragon-maestro 2.11.0** und **aragon-ai 2.3.26** oder neuer.
- **Pushover** auf dem Smartphone jeder Person, die alarmiert werden soll, und einen
  API Token: siehe [Pushover einrichten](pushover-setup-guide.de.md).
- Freiwillig, für E-Mails: ein Gmail-Konto mit App-Passwort, siehe
  [Gmail einrichten](gmail-setup-guide.de.md).
- **Zugang zum Maestro als root.** Der Alarmdienst hat noch keine Seite in der
  Weboberfläche des Maestro. Vorläufig wird er in einer Datei auf dem Maestro
  eingerichtet. Wenn Du damit nicht vertraut bist, frage Deinen Installateur.

## Was einen Alarm auslöst

| Ereignis | Priorität am Anfang | Voraussetzung |
|--------|----|-------|
| **Hilferuf**: Jemand sagt „Hilfe“ und bestätigt es oder antwortet nicht | emergency | Voice Application vom 19.12.2026 oder neuer |
| **KNX-Sensor**, zum Beispiel Wasser | emergency | reines KNX-Gateway (all-KNX) mit dem Aragon-KNX-Dienst |
| **Abwesenheit**: lange keine Bewegung, obwohl Aktivität erwartet wurde | high | Aktivitätsüberwachung auf dem Maestro eingerichtet |
| **Routine** mit einem Alarm | wie in der Routine, sonst high | AI Boost zum Erstellen der Routine |
| **Ungewöhnliches Geräusch** | off | Geräuscherkennung |

Die Priorität bestimmt, wie deutlich der Alarm ist:

| Priorität | Auf dem Smartphone |
|---|---------|
| `normal` | eine Nachricht; ohne Ton während der Ruhezeit, die in Pushover eingestellt ist |
| `high` (hoch) | eine Nachricht mit Ton, auch während der Ruhezeit |
| `emergency` (Notfall) | wiederholt sich, bis jemand bestätigt |
| `off` (aus) | kein Alarm |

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

### Schritt 1: Die Einstellungsdatei anlegen

Melde Dich als root am Maestro an und gib ein:

```
cd /opt/aragon-maestro/aragon-alarm
ls /etc/aragon-alarm/config.json
```

Gibt es die Datei noch nicht, lege sie aus dem Beispiel an. (Gibt es sie schon,
überspringe diesen Befehl: Er würde Deine Einstellungen ersetzen.)

```
install -m 600 config.example.json /etc/aragon-alarm/config.json
```

### Schritt 2: Deine Einstellungen eintragen

Öffne die Datei:

```
nano /etc/aragon-alarm/config.json
```

Fülle sie so aus. Ersetze die Texte in Großbuchstaben durch Deine eigenen Codes:

```json
{
  "enabled": true,
  "app_token": "DEIN-PUSHOVER-API-TOKEN",
  "home_name": "Haus Müller",
  "language": "de",
  "gmail": {
    "address": "mueller.home@gmail.com",
    "app_password": "DEIN-APP-PASSWORT"
  },
  "email_only": [],
  "contacts": [
    {
      "name": "Anna",
      "user_key": "USER-KEY-VON-ANNA",
      "email": "anna@example.com"
    },
    {
      "name": "Ben",
      "user_key": "USER-KEY-VON-BEN",
      "email": ""
    }
  ],
  "types": {
    "help_call": "emergency",
    "absence": "high",
    "sound": "off",
    "custom": "high"
  },
  "knx": []
}
```

- **Ohne E-Mail:** Lass `address`, `app_password` und das `email` der Kontakte leer
  (`""`).
- Jeder Text steht in geraden Anführungszeichen (`"`). Zwischen zwei Einträgen steht
  ein Komma, nach dem letzten keines.

Speichere mit **Strg+O** und **Enter**, schließe mit **Strg+X**. Die Einstellungen
gelten nach wenigen Sekunden, ohne Neustart.

Prüfe sie dann, und zwar jedes Mal, wenn Du etwas änderst. Dabei wird nichts gesendet:

```
venv/bin/python alarm_cmd.py check
```

Jede Zeile sollte mit `OK` beginnen:

```
OK    Anna: devices annas-phone
OK    Ben: devices pixel
OK    Gmail login, 1 contact(s), 0 other recipient(s)
```

### Schritt 3: Testen

Sag Deinen Kontakten vorher Bescheid: **Ein Test geht an alle.**

1. Schalte ein Smartphone stumm, so wie es nachts wäre.
2. Sende einen Test-Notfall:

   ```
   venv/bin/python alarm_cmd.py test emergency
   ```

3. Die Smartphones zeigen „Testalarm“. Warte eine Minute: Er ertönt noch einmal.
4. Bestätige ihn auf einem Smartphone. Die anderen erhalten „Bestätigt von ...“.
5. Sieh Dir das Ergebnis an:

   ```
   venv/bin/python alarm_cmd.py list
   ```

   Die letzte Zeile zeigt `acknowledged by` und den Namen.

`alarm_cmd.py test` ohne „emergency“ sendet eine einzelne normale Nachricht, zum
Beispiel nachdem Du einen Kontakt hinzugefügt hast.

Wiederhole den Test von Zeit zu Zeit und wenn jemand ein neues Smartphone hat.

## Alle Einstellungen

| Einstellung | Bedeutung |
|---|------------|
| `enabled` | `true`: ein. `false`: Der Dienst sendet nichts |
| `app_token` | der API Token von Pushover |
| `home_name` | steht am Anfang jedes Titels, nützlich bei mehr als einem Zuhause. Kann leer bleiben |
| `language` | Sprache der Nachrichten: `en`, `de` oder `fr` |
| `gmail` | Gmail-Adresse und App-Passwort zum Senden. Ohne E-Mail beide leer lassen |
| `email_only` | Adressen, an die Routinen schreiben dürfen, die aber keine Alarme erhalten, zum Beispiel `["service@example.com"]` |
| `contacts` | bis zu 10 Personen. `name` erscheint beim Bestätigen; `user_key` für Alarme auf dem Smartphone; `email` für Kopien. Ein Kontakt braucht mindestens eines der beiden |
| `types` | Priorität jeder Alarmart: `off`, `normal`, `high` oder `emergency`. `custom` ist ein Alarm einer Routine, die keine Priorität nennt |
| `knx` | Sensoren, die einen Alarm auslösen, siehe unten |

Mindestens ein Kontakt braucht einen `user_key`. E-Mail allein löst keinen Alarm auf
einem Smartphone aus, und niemand könnte ihn bestätigen.

Verwende den eigenen User Key jeder Person, nicht den Key einer Pushover-Gruppe: Dann
siehst Du, wer bestätigt hat.

## Wasser- und andere KNX-Sensoren

Trage unter `knx` jeden Sensor einzeln ein:

```json
"knx": [
  {
    "address": "1/2/3",
    "name": "Wassersensor Küche",
    "alarm_value": true,
    "priority": "emergency"
  },
  {
    "address": "1/2/4",
    "name": "Wassersensor Keller",
    "alarm_value": true,
    "priority": "emergency"
  }
]
```

- `address`: die Gruppenadresse, auf der der Sensor meldet. Dein Installateur findet
  sie in der ETS.
- `name`: erscheint im Alarm, zum Beispiel „Wassersensor Küche meldet einen Alarm.“
- `alarm_value`: `true`, wenn der Sensor bei Alarm 1 sendet, `false`, wenn er 0 sendet.
- `priority`: wie in der Tabelle oben.

Ein Sensor löst einen Alarm aus, bis er wieder im Normalzustand ist. Ein unbestätigter
Alarm endet nicht, wenn der Sensor wieder normal meldet: Jemand sollte nachsehen.

Teste jeden Sensor wirklich, zum Beispiel mit einem feuchten Tuch am Wassersensor.

## Alarme und E-Mails aus Routinen

Im Aragon-Chat kannst Du Routinen erstellen, die einen Alarm oder eine E-Mail senden:

- „Wenn die Gefriertruhe im Keller 30 Minuten lang über -10 Grad liegt, sende einen Alarm
  ‚Die Gefriertruhe wird warm‘.“
- „Sende jeden Tag um 6 Uhr eine E-Mail an anna@example.com mit einem Bericht über
  Probleme des Aragon-Systems.“

Ein Alarm geht an alle Kontakte. Eine E-Mail geht nur an Adressen in den Einstellungen:
das `email` eines Kontakts oder eine Adresse unter `email_only`. Mehr Beispiele:
[Aragon Routines](routines-user-guide.de.md#alarme-aufs-smartphone).

- Verwende für einen Wassersensor entweder die Einstellung `knx` oder eine Routine,
  nicht beides. Sonst kommt jeder Alarm doppelt. Die Einstellung `knx` ist sicherer:
  Sie bemerkt auch ein Leck, das während eines Neustarts des Maestro begonnen hat.
- Dieselbe Routine löst innerhalb von 10 Minuten keinen zweiten Alarm aus.
- Routinen können bis zu 10 E-Mails pro Stunde senden.

So probierst Du den Bericht ohne Routine aus:

```
venv/bin/python alarm_cmd.py report anna@example.com
```

Er kommt nach einer bis drei Minuten an. Mit `detailed` am Ende enthält der Bericht jede
einzelne Prüfung.

## Wenn etwas nicht funktioniert

Führe zuerst die Prüfung aus:

```
cd /opt/aragon-maestro/aragon-alarm
venv/bin/python alarm_cmd.py check
```

| Was Du siehst | Was Du tun kannst |
|------|---------|
| `config.json is not valid JSON (line 12)` | sieh Dir diese Zeile und die davor an: Oft fehlt ein Komma oder ein Anführungszeichen |
| `app_token must be 30 letters and digits` | der API Token ist unvollständig, oder der Beispieltext steht noch da |
| `switched off, or app_token or contacts are missing` | setze `enabled` auf `true`; trage den Token und mindestens einen `user_key` ein |
| `FAIL` neben dem Namen eines Kontakts | der User Key ist falsch, der API Token ist falsch (dann bei allen), oder die Person hat kein aktives Gerät in Pushover |
| `Gmail refused the address or app password` | erstelle ein neues App-Passwort. Es gilt nicht mehr, wenn das Google-Passwort geändert wurde |
| `email contacts, but gmail address or app_password is missing` | fülle `gmail` aus oder entferne das `email` der Kontakte |
| Alles `OK`, aber das Smartphone bleibt stumm | siehe [Pushover einrichten, Schritt 3](pushover-setup-guide.de.md#schritt-3-einen-notfall-auch-nachts-hören) |
| Alles `OK`, aber es kommt gar keine Nachricht | prüfe in Pushover, ob das Smartphone aktiv ist und die Testzeit nicht abgelaufen ist |
| Jeder Alarm kommt doppelt | der Maestro sendet auch Pushover-Nachrichten aus einem eigenen Node-RED-Reiter: Schalte diesen Reiter aus |
| Die E-Mail kommt nicht an | sieh im Spam-Ordner nach |

**Führe die Prüfung nach jeder Änderung aus.** Hat die Einstellungsdatei einen Fehler,
verwendet der Dienst die letzten richtigen Einstellungen nur bis zum nächsten Neustart,
und der Maestro startet jede Nacht neu. Danach werden keine Alarme und keine E-Mails mehr
gesendet, bis der Fehler behoben ist. Der Systembericht im Aragon-Chat zeigt einen solchen
Fehler („Ist mit dem Maestro alles in Ordnung?“). Kommt Dein täglicher Bericht per E-Mail
nicht mehr, frage dort nach.

Mehr Einzelheiten für den Support:

```
systemctl status aragon-alarm
journalctl -u aragon-alarm -n 50
```

## Gut zu wissen

- **Kein Internet zu Hause:** Der Maestro versucht es einen Tag lang weiter. Die Nachricht
  zeigt, wann das Ereignis war, nicht nur, wann sie ankam.
- **Neustart des Maestro:** Ein offener Alarm läuft danach weiter.
- **Ein Sensor, der defekt ist oder keine Verbindung hat, löst keinen Alarm aus.**
- **Deine Daten:** Der Name des Zuhauses, der Raum und das Ereignis laufen über Pushover,
  bei E-Mail über Google. Sag Deinen Kontakten, dass Du ihre Daten eingetragen hast.
- **Deine Codes** stehen in der Einstellungsdatei, die nur root lesen kann. Kopiere die
  Datei nicht in E-Mails oder Chats.
- **Ausschalten:** Setze `enabled` auf `false`.
