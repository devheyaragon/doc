# Pushover für Aragon-Alarme einrichten

Pushover ist eine App, die die Alarme Deines Maestro auf dem Smartphone empfängt.
Diese Anleitung zeigt, wie Du die Konten anlegst und wo Du die zwei Codes findest,
die der Maestro braucht:

| Code | Was er ist | Wie viele |
|---|---|---|
| **API Token** | weist Deinen Maestro als Absender aus | einer für das Zuhause |
| **User Key** | bezeichnet die Person, die die Alarme erhält | einer pro Person |

Danach geht es mit der [Anleitung zum Alarmdienst](alarm-service-user-guide.de.md)
weiter.

Die Namen der Menüs und Knöpfe von Pushover stehen hier auf Englisch.

## Was es kostet

Pushover ist ein Dienst von Pushover, LLC, nicht von Aragon. Du hast Dein eigenes
Konto und bezahlst direkt bei Pushover. Stand Dezember 2026:

- 30 Tage kostenlos testen.
- Danach einmalig 4,99 US-Dollar für jede Plattform (iPhone/iPad, Android oder
  Desktop), die eine Person nutzt. Es gibt kein Abonnement.
- 10.000 Nachrichten im Monat sind enthalten.

Aktuelle Preise: <https://pushover.net/pricing>.

**Nach der Testzeit erhält ein Smartphone ohne Kauf keine Alarme mehr.** Kaufe die
Lizenz rechtzeitig, für jede Person, die alarmiert werden soll.

## Schritt 1: Jede Person: App installieren und Konto anlegen

Jede Person, die Alarme erhalten soll, macht das auf ihrem eigenen Smartphone.

1. Installiere **Pushover** aus dem App Store (iPhone) oder von Google Play
   (Android).
2. Öffne die App. Sie führt Dich durch das Anlegen des Kontos und meldet das
   Smartphone an. Erlaube Mitteilungen, wenn das Smartphone danach fragt.
3. Finde Deinen **User Key**: 30 Buchstaben und Ziffern. Pushover schickt ihn per
   E-Mail. Er steht auch in der App unter **Settings** und nach der Anmeldung oben
   auf <https://pushover.net>.
4. Gib den User Key der Person, die den Maestro einrichtet. Er kommt auf die Webseite des
   Maestro: **Alarme**, **Kontakte**, **Kontakt hinzufügen**.

Ein Konto kann mehrere Geräte haben, zum Beispiel ein Smartphone und ein Tablet. Die
Alarme kommen auf allen an.

## Schritt 2: Eine Person: API Token für den Maestro erstellen

Das macht nur eine Person, für das ganze Zuhause.

1. Melde Dich auf <https://pushover.net> an.
2. Öffne <https://pushover.net/apps/build> (oder **Create an Application/API Token**
   unten auf der Startseite).
3. **Name:** zum Beispiel *Aragon*. Dein Smartphone zeigt diesen Namen als Absender.
   Die übrigen Felder und das Symbol sind freiwillig.
4. Stimme den Bedingungen zu und klicke auf **Create Application**.
5. Kopiere den **API Token**: 30 Buchstaben und Ziffern.
6. Trage ihn auf der Webseite des Maestro ein: **Alarme**, **Konten**, **API Token von
   Pushover**, dann **Speichern**.

Verwechsle die beiden Codes nicht: Der User Key steht auf der Startseite, der API
Token auf der Seite der Anwendung, die Du gerade erstellt hast.

## Schritt 3: Einen Notfall auch nachts hören

Ein Smartphone, das stumm geschaltet ist oder auf „Nicht stören“ steht, bleibt
still, wenn Du Pushover keinen Ton erlaubst. Mach das auf jedem Smartphone.

**iPhone**

1. Öffne in der Pushover-App **Settings** und schalte **Critical Alerts** für die
   Priorität „Emergency“ ein, auf Wunsch auch für „High“.
2. Bestätige die Frage, die das iPhone anzeigt.
3. Wähle in der Pushover-App die Lautstärke für diese Hinweise. Sie richten sich
   nicht nach der Lautstärke des Smartphones.

**Android**

1. Wische vom oberen Bildschirmrand nach unten und halte **Bitte nicht stören**
   gedrückt.
2. Tippe auf **Apps**, dann auf **Apps hinzufügen**, und wähle **Pushover**.
3. Erlaube alle Benachrichtigungen und prüfe, dass alle Optionen eingeschaltet sind.
4. Nimm Pushover in den Akku-Einstellungen des Smartphones von der
   Akku-Optimierung aus. Sonst können Alarme verspätet ankommen.
5. In den Einstellungen der Pushover-App kannst Du wählen, dass ihre Töne als Wecker
   abgespielt werden. Dann sind sie auch auf einem stummen Smartphone zu hören.

Die Menüs sind je nach Hersteller und Version verschieden. Hilfe von Pushover (auf
Englisch):
[„Nicht stören“ bei Android](https://support.pushover.net/i258-overriding-do-not-disturb-on-android),
[keine Benachrichtigungen](https://support.pushover.net/i15-not-receiving-notifications-for-pushover-messages).

**Probiere es immer aus:** Schalte das Smartphone stumm und klicke auf der Seite
**Alarme** auf **Notfall testen**, wie in Schritt 3 der
[Anleitung zum Alarmdienst](alarm-service-user-guide.de.md#schritt-3-testen) beschrieben.

## Halte die Codes geheim

Wer beide Codes hat, kann Nachrichten auf Dein Smartphone senden. Veröffentliche sie
nicht und gib sie niemandem, der sie nicht braucht. Ist der API Token bekannt
geworden, erstelle in Pushover einen neuen und trage ihn im Maestro ein.
