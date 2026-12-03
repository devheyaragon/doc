# Aragon Control MCP: Ihr Zuhause von einem KI-Assistenten steuern lassen

Diese Anleitung führt Sie durch das Verbinden eines KI-Assistenten — Mistral
Vibe, Claude, ChatGPT oder eine andere kompatible App — mit Ihrem
Aragon-Control-MCP-Server,
sodass Sie Ihr Zuhause per Sprache oder Text steuern können ("Schalte das
Licht im Wohnzimmer ein", "Schließe die Rollläden im Büro").

## Was Sie vor dem Start benötigen

- **Aragon Control MCP installiert und aktiv** auf Ihrem Aragon-Maestro-Gerät.
  Falls das noch nicht eingerichtet ist, siehe die Installationsanleitung,
  die Ihrer Software beilag.
- **Die Adresse (URL) Ihres Servers und Ihr Besitzer-Passwort.** Beides
  finden Sie im Bereich Aragon Control MCP Ihrer Aragon-Maestro-App — dort
  wird die Adresse Ihres Servers angezeigt, und Sie können dort das
  Passwort festlegen, mit dem Sie sich anmelden, wenn ein Assistent eine
  Verbindung anfragt. Dies ist nicht Ihr Mistral-/Claude-/ChatGPT-/etc.-Kontopasswort.

## Die eine Regel, die überall gilt

Wo immer ein Client nach einer **Server-URL** fragt, hängen Sie am Ende
Ihrer Adresse immer `/mcp` an:

```
https://ihr-gerätename.ihr-tailnet.ts.net/aragon-control/mcp
```

Das Weglassen von `/mcp` ist der häufigste Einrichtungsfehler — der
Assistent meldet dann einen Verbindungs- oder "nicht gefunden"-Fehler, der
so aussieht, als wäre etwas kaputt, obwohl nur das letzte Stück der Adresse
fehlt. Prüfen Sie das zuerst, falls eine Verbindung jemals fehlschlägt.

---

## Mistral Vibe (früher Le Chat)

Mistral Vibe ist der Assistent von Mistral AI, einem französischen
Unternehmen mit Sitz in Paris. Bis Mai 2026 hieß er Le Chat und ist weiterhin
unter derselben Adresse erreichbar:
[chat.mistral.ai](https://chat.mistral.ai).

**Getestet:** Mit einem Aragon Maestro im Mistral-**Free**-Plan bestätigt funktionierend (Dezember 2026).

**Warum Mistral an erster Stelle steht:**

- **Ein europäisches Unternehmen unter EU-Recht.** Mistral AI hat seinen
  Sitz in der EU und unterliegt damit direkt dem EU-Recht, einschließlich der
  DSGVO (dem EU-Datenschutzrecht).
- **Daten in der EU gehostet.** Laut Mistral werden Ihre Daten
  standardmäßig in der Europäischen Union gehostet. Wo Mistral Dienstleister
  außerhalb der EU einsetzt, haben diese Verträge laut Mistral die
  Schutzmaßnahmen, die die DSGVO verlangt.
- **Kein kostenpflichtiger Plan nötig.** Benutzerdefinierte Connectors
  lassen sich in den Plänen Free, Pro und Student hinzufügen.
- **Nur ein Webbrowser.** Eine Mistral-Desktop-App ist nicht nötig.

(Die Menüpunkte von Mistral sind hier auf Englisch angegeben, da nicht
bestätigt ist, wie sie in der deutschen Oberfläche beschriftet sind.)

### Schritt 1: Bei Mistral Vibe anmelden

1. Öffnen Sie in Ihrem Browser [chat.mistral.ai](https://chat.mistral.ai).
2. Melden Sie sich an, oder klicken Sie auf **Sign up** und legen Sie ein
   kostenloses Konto an.

### Schritt 2: Die Connectors-Seite öffnen

Öffnen Sie in der **linken Seitenleiste** **Connectors**. Je nach Konto
finden Sie es stattdessen unter **Context → Connectors** oder unter Ihrem
**Konto-Avatar → Settings → Connectors**.

In den Plänen Free, Pro und Student sind Sie der Administrator Ihres Kontos
und können Connectors selbst hinzufügen. In einem **Team**- oder
**Enterprise**-Plan muss ein Administrator den Connector hinzufügen (siehe
"Für Administratoren" weiter unten).

### Schritt 3: Den Connector hinzufügen

1. Klicken Sie auf **+ Add Connector** und wechseln Sie zum Reiter **Custom
   MCP Connector** (nicht zur Liste der fertigen Connectors).
2. **Connector name:** Geben Sie einen Namen **ohne Leerzeichen und
   Sonderzeichen** ein, zum Beispiel `AragonControl`.
3. **Server URL:** Geben Sie Ihre Adresse mit `/mcp` am Ende ein, wie oben.
4. **Description** ist optional.
5. Klicken Sie auf **Connect** (bei manchen Konten **Add connector**).

### Schritt 4: Mit Ihrem Besitzer-Passwort anmelden

Vibe erkennt die Anmeldemethode selbst. Sie werden zu einer
**Aragon-Maestro**-Anmeldeseite weitergeleitet: Geben Sie dort Ihr
**Besitzer-Passwort** ein (nicht Ihr Mistral-Passwort). Nach der Anmeldung
werden Sie zurück zu Vibe geleitet und sind verbunden.

### Schritt 5: Prüfen, ob es funktioniert

Starten Sie einen **neuen Chat** und fragen Sie: *"Liste die Werkzeuge des
Connectors AragonControl auf."* Sie sollten die Aragon-Werkzeuge sehen. Danach
fragen Sie einfach in normaler Sprache, zum Beispiel *"Schalte das Licht im
Wohnzimmer ein."* Vibe wählt den Connector selbst.

**Aktionen freigeben (optional):** Öffnen Sie **Connectors → My
Connectors**, klicken Sie auf Ihre Aragon-Karte und öffnen Sie den Reiter
**Functions**. Dort können Sie für einzelne Werkzeuge **Always allow**
einschalten, damit Vibe nicht jedes Mal nachfragt. Schalten Sie es nur für
Aktionen ein, bei denen Sie sich damit wohlfühlen.

### Wenn Mistral Vibe keine Verbindung bekommt

| Problem | Was tun |
|---|---|
| "Connection failed" oder es passiert nichts | Geben Sie die Server-URL neu ein: Sie muss mit `https://` beginnen, auf `/mcp` enden und darf davor und danach keine Leerzeichen haben |
| Der Name wird abgelehnt | Entfernen Sie Leerzeichen und Sonderzeichen aus dem Connector-Namen |
| Kein Menüpunkt Connectors | Sie haben einen Team- oder Enterprise-Plan: Bitten Sie Ihren Administrator, den Connector hinzuzufügen |
| Die Werkzeuge erscheinen nicht im Chat | Starten Sie einen **neuen** Chat; die Werkzeuge des Connectors werden beim Start eines Chats geladen |
| Die Anmeldeseite schlägt fehl | Schließen Sie sie und klicken Sie erneut auf **Connect** |
| Später trennen | **Connectors → My Connectors** → Verbindung trennen |

### Für Administratoren (nur Team- und Enterprise-Pläne)

1. Öffnen Sie [console.mistral.ai](https://console.mistral.ai) (Mistral
   Studio) und melden Sie sich als Administrator an.
2. Öffnen Sie **Connectors** und klicken Sie auf **+ Add Connector**.
3. Wählen Sie **Custom MCP Connector**, geben Sie den Namen und die
   Server-URL mit `/mcp` ein und speichern Sie.
4. Der Connector steht dann den Mitgliedern Ihres Workspace zur Verfügung.
   Jedes Mitglied meldet sich beim ersten Mal mit dem
   Aragon-Besitzer-Passwort an.

## Claude (claude.ai und Claude Desktop)

1. Öffnen Sie **Einstellungen → Connectors → Benutzerdefinierten Connector
   hinzufügen.**
2. **Server-URL:** Geben Sie Ihre Adresse mit `/mcp` am Ende ein, wie oben.
3. **Authentifizierung:** Lassen Sie die erkannte Option stehen ("Immer
   erforderlich" / "Jetzt anmelden") — hier muss nichts geändert werden.
4. **OAuth-Client:** Wählen Sie **"Keine Client-ID — automatisch
   registrieren"** (kann auch als "Automatisch registrieren" beschriftet
   sein). Wählen Sie **nicht** "Anthropics gehostete Client-Metadaten
   verwenden", auch wenn diese Option als "Empfohlen" markiert sein sollte
   — sie funktioniert mit diesem Server nicht.
5. Lassen Sie **Zusätzliche Anfrage-Header** leer.
6. Absenden. Sie werden zu einer **Aragon-Maestro**-Anmeldeseite
   weitergeleitet — geben Sie dort Ihr **Besitzer-Passwort** ein (das ist
   kein Claude-Konto-Login). Nach der Anmeldung werden Sie zurück zu Claude
   geleitet und sind verbunden.

Sobald die Verbindung steht, können Sie in normaler Sprache mit Ihrem
Assistenten sprechen — auf Englisch oder, falls Ihr Assistent das
unterstützt, in einer anderen Sprache, die Sie sprechen, da der Assistent
Ihre Anfrage übersetzt, bevor sie Ihr Maestro-System erreicht. Lassen Sie
sich Ihre Räume auflisten, den Status eines Lichts prüfen oder schalten Sie
etwas ein oder aus.

**Falls eine zuvor funktionierende Verbindung plötzlich "Verbindungsproblem"
oder "Verbindung nicht möglich" anzeigt:** Klicken Sie nicht einfach auf
Erneut verbinden — entfernen Sie stattdessen den Connector und fügen Sie ihn
komplett neu hinzu, falls ein paar Versuche mit "Erneut verbinden" nicht
helfen.

**Hinweis:** Die Anmeldeseite, zu der Sie weitergeleitet werden, trägt die
Marke "Aragon Maestro", während der Connector selbst in Ihrer
Connector-Liste als "Aragon Control MCP" bezeichnet ist. Das ist so
vorgesehen — die Anmeldeseite betrifft das Haussystem, dem Sie Zugriff
gewähren, nicht den Namen des Connectors.

**Falls Sie diesen Connector zuvor in Claude Desktop über eine manuell
bearbeitete Konfigurationsdatei eingerichtet haben** (eine ältere,
inoffizielle Methode): Entfernen Sie diesen alten Eintrag und starten Sie
Claude Desktop vollständig neu, bevor Sie den offiziellen Connector wie oben
beschrieben hinzufügen. Beide gleichzeitig zu betreiben kann zu Problemen
führen.

## ChatGPT

**Zuerst den Entwicklermodus aktivieren:** Öffnen Sie in [ChatGPT](https://chatgpt.com/)
**Settings → Security and login** und schalten Sie **Developer mode** ein
— benutzerdefinierte Connectors erscheinen erst, wenn dies aktiviert ist.
(Die Menüpunkte sind hier auf Englisch angegeben, da nicht bestätigt ist,
wie sie in der deutschen ChatGPT-Oberfläche beschriftet sind.) Verwenden
Sie danach dieselbe Server-URL (mit `/mcp`) und wählen Sie die
automatische/dynamische OAuth-Registrierung, wie oben beschrieben.

**Plan-Anforderung:** Getestet und bestätigt funktionierend mit einem
persönlichen ChatGPT-**Free**-Plan, einschließlich voller Steuerung
(nicht nur Status lesen) — dafür sollte kein kostenpflichtiger Plan
nötig sein.

**Falls das Erstellen des Connectors beim ersten Versuch fehlschlägt** mit
einer Fehlermeldung wie "unterstützt keine Dynamic Client Registration":
Löschen Sie den Connector und fügen Sie ihn erneut hinzu. Es wurde
beobachtet, dass dies beim ersten Versuch fehlschlägt und beim zweiten
Versuch ohne weitere Änderung sofort funktioniert — dies scheint daran zu
liegen, dass ChatGPT selbst seinen Discovery-Prozess beim ersten Mal nicht
abschließt, nicht an einem Problem mit Ihrem Server oder Ihrer Adresse.

**Beim ersten Gebrauch nach Installation und Verbindung:** Verwenden Sie
die Schaltfläche **"Try in chat"** auf der Seite des Aragon-Plugins unter
**Installed Plugins**.

**Falls ein Befehl in Ihrer eigenen Sprache zunächst nicht funktioniert**
("Jag kunde inte tända lamporna just nu — anslutningen till hemstyrningen
misslyckades" / "Licht konnte gerade nicht eingeschaltet werden — die
Verbindung zur Haussteuerung ist fehlgeschlagen"), versuchen Sie dieselbe
Anfrage einmal auf Englisch, dann erneut in Ihrer eigenen Sprache.

## Perplexity

Perplexity unterstützt benutzerdefinierte Remote-Connectors über dieselbe
Art von Verbindung wie oben (OAuth mit automatischer Client-Registrierung).

**Plan-Anforderung:** Das Einrichten eines *benutzerdefinierten*
MCP-Connectors in Perplexity erfordert ein **kostenpflichtiges
Perplexity-Konto** — auf der kostenlosen Stufe ist dies nicht verfügbar.

## Grok

Laut xAIs eigener Dokumentation umfasst der **Free**-Plan von Grok
Connectors, und benutzerdefinierte MCP-Connectors können durch Eingabe
einer Server-URL hinzugefügt werden — dies erfordert also womöglich keinen
kostenpflichtigen SuperGrok-Plan, entgegen früherer Annahmen. **Dies wurde
noch nicht end-to-end mit Aragon Control MCP getestet**, betrachten Sie es
daher als unbestätigt, nicht als Garantie. Falls Sie es ausprobieren,
sollten dieselben Schritte gelten: Geben Sie Ihre Server-URL mit `/mcp` am
Ende ein und wählen Sie automatische/dynamische OAuth-Client-Registrierung.

## Andere Assistenten

Falls Ihr Assistent Verbindungen zu benutzerdefinierten Remote-MCP-Servern
mit OAuth 2.0/2.1 und automatischer (dynamischer) Client-Registrierung
unterstützt, sollten dieselben Schritte gelten: Geben Sie Ihre Server-URL
mit `/mcp` am Ende ein, wählen Sie automatische OAuth-Client-Registrierung,
und melden Sie sich mit Ihrem Aragon-Maestro-Besitzer-Passwort an, wenn Sie
dazu aufgefordert werden. Falls Sie mit einem hier nicht aufgeführten
Assistenten Probleme haben, kontaktieren Sie uns bitte und teilen Sie uns
mit, was passiert ist.
