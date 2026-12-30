# Gmail für Aragon-E-Mails einrichten

Der Alarmdienst Deines Maestro kann E-Mails senden: eine Kopie jedes Alarms und
E-Mails aus Routinen, zum Beispiel einen täglichen Bericht über den Maestro. Er
sendet sie von einem Gmail-Konto, das Dir gehört. Diese Anleitung zeigt, wie Du das
Konto vorbereitest.

E-Mail ist freiwillig. Alarme auf dem Smartphone funktionieren auch ohne. Der Maestro
sendet nur über Gmail, die E-Mails können aber an jede Adresse gehen. Warum er
überhaupt ein Konto braucht: siehe
[Warum kann der Maestro nicht einfach selbst E-Mails senden?](#warum-kann-der-maestro-nicht-einfach-selbst-e-mails-senden)

Am Ende brauchst Du zwei Dinge:

- die **Gmail-Adresse**
- ein **App-Passwort**: 16 Zeichen, die Google für den Maestro erzeugt. Es ist nicht
  Dein Google-Passwort.

Danach geht es mit der [Anleitung zum Alarmdienst](alarm-service-user-guide.de.md)
weiter.

## Schritt 1: Das Konto wählen

**Wir empfehlen ein eigenes Gmail-Konto für den Maestro.** Ein App-Passwort gibt Zugang zum ganzen Postfach, und es
ist auf dem Maestro gespeichert. Mit einem eigenen Konto sind Deine privaten E-Mails
nicht betroffen.

Beispiel für eine Adresse: *mueller.home@gmail.com*

So legst Du eines an:

1. Melde Dich von Deinen anderen Google-Konten ab oder nimm ein privates
   Browserfenster.
2. Öffne <https://accounts.google.com/signup>.
3. Klicke auf **Konto erstellen**, wähle die private Nutzung und folge den
   Schritten. Google fragt eventuell nach einer Telefonnummer.

Du kannst auch ein Gmail-Konto verwenden, das Du schon hast. Diese Konten können
**keine** App-Passwörter erstellen:

- Konten einer Firma, Schule oder anderen Organisation
- Konten mit Googles erweiterter Sicherheit
- Konten, deren 2-Faktor-Authentifizierung nur Sicherheitsschlüssel nutzt

## Schritt 2: 2-Faktor-Authentifizierung einschalten

Google gibt App-Passwörter nur für Konten mit 2-Faktor-Authentifizierung.

1. Melde Dich auf <https://myaccount.google.com> an.
2. Öffne **Sicherheit und Anmeldung**.
3. Wähle unter „So melden Sie sich in Google an“ die Option **2-Faktor-Authentifizierung
   aktivieren** und folge den Schritten.

## Schritt 3: Das App-Passwort erstellen

1. Öffne <https://myaccount.google.com/apppasswords> mit demselben Konto.
2. Gib einen Namen ein, zum Beispiel *Aragon*, und klicke auf **Erstellen**.
3. Google zeigt 16 Zeichen in vier Gruppen. Kopiere sie: Google zeigt sie nur dieses
   eine Mal.
4. Trage die Gmail-Adresse und das App-Passwort auf der Webseite des Maestro ein:
   **Alarme**, **Konten**, **Gmail für E-Mails**, dann **Speichern**. Mit oder ohne
   Leerzeichen, beides funktioniert.

Sagt die Seite, dass App-Passwörter nicht verfügbar sind, prüfe Schritt 2 und die
Liste in Schritt 1.

## Warum kann der Maestro nicht einfach selbst E-Mails senden?

Er könnte es versuchen, aber Du könntest Dich nicht darauf verlassen, dass die
E-Mails ankommen.

- **E-Mail-Dienste misstrauen Internetanschlüssen von zu Hause.** Infizierte
  Computer in Haushalten werden oft zum Versenden von Spam benutzt. Viele
  Internetanbieter sperren deshalb das direkte Senden, und viele E-Mail-Dienste lehnen
  E-Mails ab, die direkt von einem Privatanschluss kommen.
- **Der Absender muss überprüfbar sein.** Gmail zum Beispiel erwartet einen Absender
  mit eigener Internet-Domain, die so eingerichtet ist, dass sich seine E-Mails prüfen
  lassen. Sonst landen sie im Spam oder werden abgelehnt. Ein Maestro zu Hause hat
  keine solche Domain.
- **Ein Alarm darf nicht unbemerkt verloren gehen.** Mit Deinem eigenen Konto nimmt
  Gmail die E-Mail von einem bekannten Absender an, und der Maestro merkt sofort, wenn
  die Anmeldung nicht klappt.

**Warum nicht über einen Mailserver von Aragon?** Dann würden die E-Mails über Dein
Zuhause durch unseren Server laufen. Außerdem bräuchte jeder Maestro Zugang zu diesem
Server, und würde ein Zugang für Spam missbraucht, könnten die E-Mails aller Haushalte
gesperrt werden. Mit Deinem eigenen Konto behältst Du die Kontrolle und kannst den
Zugang jederzeit entziehen.

**Am einfachsten ist es, die E-Mail wegzulassen.** Alarme auf dem Smartphone brauchen
nur Pushover. Gmail brauchst Du nur für Kopien per E-Mail und für E-Mails aus
Routinen.

## Gut zu wissen

- **Wenn Du Dein Google-Passwort änderst, gelten alle App-Passwörter nicht mehr.**
  Erstelle ein neues und trage es im Maestro ein. Bis dahin werden keine E-Mails
  gesendet. Alarme auf dem Smartphone funktionieren weiter.
- Um den Zugang zu entziehen, öffne die Seite aus Schritt 3 und entferne *Aragon*.
- Google empfiehlt statt App-Passwörtern die Funktion „Über Google anmelden“, wo eine
  App sie anbietet. Der Alarmdienst bietet sie nicht an.
- Die E-Mails erscheinen im Ordner **Gesendet** des Kontos.
- Die ersten E-Mails können beim Empfänger im Spam-Ordner landen. Markiere sie als
  „Kein Spam“.

Hilfe von Google: [2-Faktor-Authentifizierung](https://support.google.com/accounts/answer/185839?hl=de),
[App-Passwörter](https://support.google.com/accounts/answer/185833?hl=de),
[Regeln für Absender](https://support.google.com/mail/answer/81126?hl=de).
