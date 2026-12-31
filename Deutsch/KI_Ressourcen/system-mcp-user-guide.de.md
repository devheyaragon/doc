# Aragon System MCP: Deinen Maestro von einem KI-Assistenten prüfen lassen

Mit dem Aragon System MCP kann ein KI-Assistent, der Aragon-Chat auf Deinem Maestro oder einer wie
Claude, in Deinen Aragon
Maestro hineinschauen und herausfinden, warum etwas nicht funktioniert: ein
Satellit, der nicht reagiert, Sprachbefehle, die nichts bewirken, ein
langsames System nach einem Update. Du beschreibst das Problem in Deinen
eigenen Worten; der Assistent prüft den Maestro selbst und erklärt, was er
findet.

Er liest nur. Er ändert nie eine Einstellung, startet nichts neu und schaltet
kein Gerät.

Es gibt zwei Wege, ihn zu nutzen:

1. **Der Aragon-Chat auf Deinem Maestro** (empfohlen). Die eigene Chat-Seite
   des Maestro, betrieben mit AI Boost, hat den System MCP eingebaut. Er
   ist dort immer an und eingeschaltet und braucht kein zusätzliches Konto.
2. **Dein eigener KI-Assistent**, etwa Mistral Vibe, Claude oder ChatGPT,
   über einen Connector. Dafür brauchst Du Remote Connect und ein Konto bei diesem
   Assistenten. Dieser Zugang ist aus, bis Du ihn einschaltest, und schaltet
   sich nach 48 Stunden selbst wieder aus.

## Was er prüfen kann

| Bereich | Was der Assistent sehen kann |
| ----------- | ------------------------------------------------------------ |
| Zustand | Die vollständige Zustandsprüfung des Maestro: Pakete, Dienste, Ports, Sprachmodelle, das Gateway, der KI-Assistent, AI Boost, der Alarmdienst, Speicherplatz und Arbeitsspeicher; der Standort, der auf der Maestro-Seite eingestellt ist |
| Fehler | Warnungen und Fehler in den Protokollen jedes Aragon-Dienstes, jeweils mit dem Zeitpunkt |
| Änderungen | Sprachwechsel, Sprachtraining, gespeicherte AI-Boost-Einstellungen, Neustarts (und was sie ausgelöst hat), Anmeldungen, das letzte Update und was es geändert hat |
| Leistung | CPU, Arbeitsspeicher, Auslagerung und Temperatur der letzten Stunden, und welches Programm eine Spitze verursacht hat |
| Sprache | Wie viele Sprachbefehle an AI Boost gingen, wie schnell die Antworten kamen, Wiederholungen (nur Zahlen) |
| KNX-Gateway | Gateway-Typ und Adresse, ob die Verbindung funktioniert, die Geräte und Räume, die Aragon davon geladen hat; die KNX-Schnittstelle neben einem anderen Gateway |
| Satelliten | Raum, Aktivierungswort, Firmware und Netzwerkverbindung jedes Satelliten; Satelliten, die der Maestro nicht findet |
| Einrichtung | Die Schritte der Inbetriebnahme aus dem Handbuch, jeder mit dem Stand dieses Maestro, und der nächste Schritt |
| Anleitungen | Aragons eigene Anleitungen und Videos, damit die Antwort Dich auf die richtige Seite verweisen kann |

## Was geteilt wird, und was nie

Der Assistent sieht Systeminformationen: Zustände, Versionen, Einstellungen
ohne ihre geheimen Werte, und Protokollzeilen. Im Aragon-Chat gehen diese
Informationen an den Dienst von AI Boost (Scaleway in Paris, EU); über Mistral Vibe an Mistral AI (ein
Unternehmen mit Sitz in der EU, das Daten standardmäßig in der EU hostet);
über Claude an Anthropic; über einen anderen Assistenten an dessen Anbieter.

Dazu gehört der Standort, der auf der Maestro-Seite eingestellt ist, aber nur Stadt
und Land (seit aragon-ai 2.3.26). Er steht auch im Support-Bericht.

Nie geteilt werden:

- **Passwörter und Schlüssel.** Sie werden aus allem entfernt, was der
  Connector zurückgibt, auch Benutzername und Passwort Deines KNX-Gateways.
- **Was zu Hause gesagt wurde.** Sprache wird nur als Anzahl und Zeiten
  gemeldet, nie als Text.
- **Aufnahmen.** Der Connector hat keinen Zugriff auf Audio.

## Weg 1: Der Aragon-Chat auf Deinem Maestro (empfohlen)

Der schnellste Weg. Auf der eigenen Chat-Seite des Maestro, betrieben mit AI Boost, ist der System MCP immer an und eingeschaltet. Du brauchst kein
zusätzliches Konto: kein Mistral-, Claude- oder ChatGPT-Konto, kein Remote Connect und
keinen Schalter Fern-Support.

**Was Du brauchst:** AI Boost ist auf Deinem Maestro eingerichtet und
eingeschaltet. Falls noch nicht, lies [Einrichtung von AI Boost](cloud-ai-server-setup-guide.de.md).

1. Öffne den Chat mit **Aragon KI-Chat** oben auf der Maestro-Seite. **Aragon
   System** ist in jedem neuen Gespräch bereits eingeschaltet.
2. Beschreibe das Problem so, wie Du es einem Menschen erklären würdest. Zum
   Beispiel:

   - "Mein Maestro reagiert nicht mehr auf Sprachbefehle. Finde heraus, warum,
     und sag mir, was Du geprüft hast."
   - "Der Satellit im Wohnzimmer reagiert nicht. Was ist los?"
   - "Sprachbefehle schalten kein Licht. Ist mein KNX-Gateway verbunden?"
   - "Seit dem letzten Update ist etwas kaputt. Was hat sich geändert?"
   - "War gestern zwischen 18:00 und 22:00 Uhr etwas Ungewöhnliches auf meinem
     Maestro?"
   - "Wie ändere ich das Aktivierungswort eines Satelliten?"
   - "Hilf mir, das Aragon-System einzurichten: Welche Schritte gibt es, und was
     ist noch zu tun?"

Der Assistent wählt selbst, welche Prüfungen er ausführt. Gute Antworten
sagen, was geprüft wurde, was normal ist und was nicht, und verweisen auf die
passende Aragon-Anleitung.

Weil die Beschreibungen der Prüfungen mit jeder Nachricht mitgehen, kostet
jede Nachricht an AI Boost etwas mehr. Solange die Prüfungen angeboten
werden, kann der Chat keine Webseiten öffnen. Für ein Gespräch ohne sie öffne
**MCP-Server**, schalte **Aragon System** aus und starte ein **Neues
Gespräch**. Wenn Du den Chat über die Maestro-Seite öffnest, ist es wieder
eingeschaltet.

## Weg 2: Mistral Vibe, Claude, ChatGPT oder ein anderer KI-Assistent

Dein eigener KI-Assistent kann dieselben Prüfungen über einen Connector
ausführen. Dieser Zugang ist aus, bis Du ihn einschaltest, und schaltet sich
nach 48 Stunden selbst wieder aus.

### Was Du vor dem Start brauchst

- **Remote Connect eingerichtet** auf Deinem Maestro, mit einem
  Besitzer-Passwort. Es ist dasselbe Passwort wie für Aragon Control MCP.
  Falls Du es noch nicht eingerichtet hast, lies [Aragon Control MCP: Ihr
  Zuhause von einem KI-Assistenten steuern lassen](mcp-client-setup-guide.de.md).
- **Einen KI-Assistenten, der benutzerdefinierte Connectors unterstützt**,
  zum Beispiel Mistral Vibe (jeder Plan, auch Free), Claude (claude.ai oder
  Claude Desktop) oder ChatGPT mit eingeschaltetem Developer mode.

### Schritt 1: Einschalten

1. Öffne die Maestro-Seite und wähle im Menü **Fernzugriff**. Die Karte heißt
   **FERN-SUPPORT**.
2. Klicke auf **Für 48 Stunden einschalten** und gib Dein Besitzer-Passwort
   ein.
3. Der Abschnitt zeigt, bis wann der Zugang eingeschaltet ist, und Deine
   Connector-Adresse mit einer Kopieren-Schaltfläche.

Mit **Jetzt ausschalten** kannst Du ihn jederzeit ausschalten. Der Assistent
verliert dann sofort den Zugriff. Erneutes Einschalten startet ein neues
48-Stunden-Fenster und meldet jeden vorher verbundenen Assistenten ab: Er muss
sich neu anmelden. Eine Änderung des Besitzer-Passworts im Abschnitt
Aragon Control MCP bewirkt dasselbe.

### Schritt 2: Deinen Assistenten verbinden

Deine Connector-Adresse endet auf `/aragon-system/mcp`:

```
https://dein-geraetename.dein-tailnet.ts.net/aragon-system/mcp
```

Kopiere sie aus dem Abschnitt Fern-Support. Das fehlende `/mcp` am Ende ist
der häufigste Einrichtungsfehler.

**Mistral Vibe (früher Le Chat)**

**Getestet:** Mit einem Aragon Maestro im Mistral-**Free**-Plan bestätigt
funktionierend (Dezember 2026).

Mistral AI ist ein europäisches Unternehmen mit Sitz in Paris. Es unterliegt
direkt dem EU-Recht, einschließlich der DSGVO, und hostet Deine Daten
standardmäßig in der EU. Du brauchst nur einen Webbrowser, und der Free-Plan
reicht aus. (Die Menüpunkte sind auf Englisch angegeben, da die Beschriftung
der deutschen Oberfläche nicht bestätigt ist.)

1. Öffne [chat.mistral.ai](https://chat.mistral.ai), melde Dich an und öffne
   **Connectors** in der linken Seitenleiste (bei manchen Konten: **Context →
   Connectors** oder **Konto-Avatar → Settings → Connectors**).
2. Klicke auf **+ Add Connector** und wechsle zum Reiter **Custom MCP
   Connector**.
3. **Connector name:** ein Name ohne Leerzeichen und Sonderzeichen, zum
   Beispiel `AragonSystem`.
4. **Server URL:** Deine Adresse, mit `/mcp` am Ende. Klicke auf **Connect**.
5. Gib auf der Anmeldeseite **Aragon Maestro** Dein **Besitzer-Passwort**
   ein (nicht Dein Mistral-Passwort). Du wirst zu Vibe zurückgeleitet und bist
   verbunden.

In einem Team- oder Enterprise-Plan fügt ein Administrator den Connector in
[console.mistral.ai](https://console.mistral.ai) hinzu. Mehr Details findest
Du im Abschnitt Mistral Vibe von [Aragon Control MCP: Ihr Zuhause von einem
KI-Assistenten steuern lassen](mcp-client-setup-guide.de.md).

**Claude (claude.ai und Claude Desktop)**

1. Öffne **Einstellungen → Connectors → Benutzerdefinierten Connector
   hinzufügen** und gib ihm einen Namen, zum Beispiel "Aragon System".
2. **Server-URL:** Deine Adresse, mit `/mcp` am Ende.
3. **OAuth-Client:** Wähle **"Keine Client-ID — automatisch registrieren"**.
   Wähle **nicht** "Anthropics gehostete Client-Metadaten verwenden".
4. Lass **Zusätzliche Anfrage-Header** leer und sende ab.
5. Gib auf der Anmeldeseite **Aragon Maestro** Dein **Besitzer-Passwort**
   ein (nicht Dein Claude-Passwort). Du wirst zu Claude zurückgeleitet und
   bist verbunden.

**ChatGPT:** Schalte in **Settings → Security and login** den **Developer
mode** ein und füge dann einen Connector mit derselben Adresse und
automatischer OAuth-Registrierung hinzu.

Aragon Control MCP und der System MCP sind zwei getrennte Connectors mit zwei
Adressen. Du kannst beide haben: Der eine steuert Dein Zuhause, der andere
prüft es.

### Schritt 3: Deine Frage stellen

Starte einen neuen Chat, achte darauf, dass der Connector in diesem Chat
eingeschaltet ist, und stelle Deine Frage wie bei Weg 1.

**Jede Prüfung vor dem Ausführen sehen:** Weil die Prüfungen nur lesen, darf
Dein Assistent sie ohne Nachfrage ausführen. In Mistral Vibe öffnest Du
**Connectors → My Connectors**, klickst auf den Connector und lässt im Reiter
**Functions** **Always allow** für die Prüfungen aus, die Du freigeben
möchtest. In Claude öffnest Du die Einstellungen des Connectors und stellst
die gewünschten Werkzeuge, zum Beispiel **Recent errors** und **Support report**, auf
**Genehmigung erforderlich** (in der englischen Oberfläche **Needs approval**).

## Einen Bericht an den Aragon-Support senden

Bitte den Assistenten: *"Erstelle einen Support-Bericht und gib ihn mir als
Text zum Senden an den Aragon-Support."* Der Bericht enthält dieselben Fakten,
die der Assistent gesehen hat, mit Datum und Uhrzeit, sodass der Support genau
sieht, was geprüft wurde. Erstelle nach einer Korrektur einen zweiten Bericht,
um zu zeigen, was sich geändert hat.

## Wenn Dein Assistent keine Verbindung bekommt

- **"Verbindung nicht möglich" oder "Dienst nicht verfügbar":** Der
  Fern-Support ist aus, oder seine 48 Stunden sind abgelaufen. Schalte ihn
  auf der Maestro-Seite wieder ein und verbinde neu.
- **Die Verbindung hat funktioniert und verlangt jetzt eine neue Anmeldung:**
  Der Fern-Support wurde erneut eingeschaltet oder das Besitzer-Passwort
  geändert, was frühere Verbindungen abmeldet. Melde Dich mit Deinem
  Besitzer-Passwort an.
- **Neu verbinden hilft nicht:** Entferne den Connector in Deinem Assistenten
  und füge ihn erneut hinzu.
- **Mistral Vibe: Die Werkzeuge erscheinen nicht:** Starte einen neuen Chat;
  Vibe lädt die Werkzeuge des Connectors beim Start eines Chats.
- **Der Abschnitt meldet "Remote Connect ist nicht verbunden":** Der Maestro
  ist gerade nicht mit Tailscale verbunden. Der Fern-Support funktioniert
  von selbst wieder, sobald Remote Connect verbunden ist; Aus- und
  Einschalten ist nicht nötig.
- **Die Adresse antwortet überhaupt nicht:** Remote Connect muss eingerichtet
  und erreichbar sein. Prüfe den Status unter Fernzugriff auf der
  Maestro-Seite.

## Grenzen

- Der Assistent erklärt; er repariert nicht. Die Änderung machst Du oder der
  Aragon-Support.
- Er kann keinen Maestro prüfen, der ausgeschaltet ist oder keine
  Internetverbindung hat.
- Er sieht das KNX-Gateway, die Satelliten und den Node-RED-Flow von der
  Seite des Maestro: ob sie antworten und was sie melden, nicht ihre eigenen
  internen Einstellungen.
