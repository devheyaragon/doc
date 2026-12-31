# Aragon AI Assistent — FAQ Sicherheit & Datenschutz

**System:** Aragon Maestro | Modell: Qwen (via llama.cpp); mit AI Boost auch DeepSeek (Scaleway) | Oberfläche: llama-ui + eigene MCP-Server  
**Zielgruppe:** Kunden und Endnutzer  
**Stand:** Dezember 2026

---

## Überblick

Dieses Dokument beantwortet die häufigsten Fragen von Kunden zum verwendeten KI-Modell im Aragon-Assistenten, seinem Sicherheitsprofil und den konkreten Maßnahmen zum Schutz von Nutzerdaten und Systemintegrität. Es ist auf Ehrlichkeit, Transparenz und technische Genauigkeit ausgerichtet.

> **Die Fragen 1 bis 5 behandeln die KI auf dem Maestro selbst, Frage 6 behandelt AI Boost.** Mit der Option **AI Boost** gehen Sprachbefehle, die Aragon nicht selbst versteht, und die Fragen im Aragon KI-Chat an einen KI-Dienst in Paris (Scaleway). AI Boost ist ausgeschaltet, bis Sie es mit einem eigenen API-Schlüssel einschalten. Was gesendet wird: [Einrichtungsanleitung für AI Boost](cloud-ai-server-setup-guide.de.md#was-an-scaleway-gesendet-wird).

---

## F1 — Welches KI-Modell verwendet Aragon, und warum wird es manchmal als „unsicher" bezeichnet?

### Das Modell

Aragon verwendet **Qwen**, eine Familie großer Sprachmodelle (LLMs), die von **Alibaba Cloud** entwickelt und als Open-Weight-Modelle unter permissiven Lizenzen veröffentlicht wurden. Die eingesetzte Variante läuft lokal über **llama.cpp**, eine weit verbreitete Open-Source-Inferenz-Engine.

### Was „unsicher" tatsächlich bedeutet

Der Begriff „unsicher" in der KI-Sicherheitsliteratur bedeutet **nicht**, dass das System gefährlich zu bedienen ist oder dass Ihre Daten gefährdet sind. Er bezieht sich speziell auf **Schwächen bei Inhalts-Schutzmaßnahmen (Guardrails)** — das heißt, das Modell kann unter Umständen durch adversarielle Eingaben (sogenannte „Jailbreaks") dazu gebracht werden, schädliche Texte zu erzeugen, wie Schadcode, gefährliche Anleitungen oder Betrugs-Inhalte.

Unabhängige Evaluierungen haben Qwen-Modelle in dieser Dimension als kritisch schwach eingestuft. Vergleichbare Probleme bestehen bei Modellen wie DeepSeek und in geringerem Maß bei westlichen Modellen wie GPT-4 und Llama. Kein kommerzielles LLM gilt heute als vollständig sicher gegenüber allen adversariellen Eingaben.

### Was das in der Praxis bedeutet

Für den Aragon-Einsatz gilt:

- Das Modell erhält nur die **Werkzeuge, die Aragon anbietet**; die Anforderung eines anderen Werkzeugs wird nicht ausgeführt
- Alle Modellausgaben werden über **eigene MCP-Server** geleitet, die mögliche Aktionen des Modells einschränken
- Das Modell hat **keinen eigenen Internetzugang**; Abfragen wie das Wetter oder eine Websuche führen getrennte Werkzeuge aus
- Der Assistent **eignet sich nicht für kritische oder hochriskante Entscheidungen** (medizinische, rechtliche oder finanzielle Beratung mit Regulierungsanforderungen)

---

## F2 — Ist Qwen ein chinesisches Modell? Besteht das Risiko, dass meine Daten nach China übertragen werden?

### Modellherkunft vs. Datenziel

Qwen wird von Alibaba Cloud, einem chinesischen Unternehmen, entwickelt und unterliegt in seiner Cloud-Form chinesischer Rechtsprechung. Der Aragon-Einsatz verwendet jedoch die **Open-Weight-Version** von Qwen — die Modellgewichte werden einmalig heruntergeladen und laufen vollständig auf lokaler Infrastruktur.

Das bedeutet:

- Keine Anfragen, Prompts oder Antworten werden an Alibaba-Cloud-Server übermittelt
- Das Modell selbst ruft keine externen Dienste auf
- Alibaba hat keine technische Möglichkeit, auf Gesprächsdaten zuzugreifen

### DSGVO-Implikationen

Solange AI Boost ausgeschaltet ist, verarbeitet die KI alles lokal. Damit erfüllt der Einsatz **DSGVO-Artikel 25** (Datenschutz durch Technikgestaltung) und vermeidet die Pflichten aus **Artikel 44** zu Drittlandübermittlungen. Der Betreiber handelt als **Nutzer eines Open-Weight-Modells**, nicht als Cloud-Service-Abonnent — eine rechtlich eigenständige und risikoärmere Rolle im Sinne des EU-KI-Gesetzes.

---

## F3 — Ist das System zu 100 % sicher?

### Die ehrliche Antwort

Kein KI-System ist zu 100 % sicher — und jeder Anbieter, der das behauptet, sollte kritisch hinterfragt werden. Der Aragon-Assistent bietet starke, nachweisbare Schutzmaßnahmen, trägt aber wie alle LLM-basierten Systeme inhärente Einschränkungen, die Kunden kennen sollten.

**Was garantiert wird:**

- Nutzerdaten verlassen die lokale Infrastruktur nicht, solange AI Boost ausgeschaltet ist. Einzige Ausnahme: Bei einer Frage nach Wetter, Nachrichten oder Fakten gehen der Ort oder die Suchwörter an den Auskunftsdienst
- Die Modellgewichte enthalten keinen ausführbaren Code oder versteckte Exfiltrations-Mechanismen — das GGUF-Format (verwendet von llama.cpp) ist nicht ausführbares Gewichts-Datenformat
- Der Zugriff auf Werkzeuge (Dateisystem, APIs, Shell-Befehle) wird ausschließlich über abgegrenzte MCP-Server kontrolliert; das System exponiert keine Befehle auf Betriebssystemebene
- Die Integrität der Modell-Checkpoints ist über SHA-256-Hashes verifizierbar, abgeglichen mit den offiziellen Qwen-Releases auf HuggingFace

**Was nicht garantiert werden kann:**

- Faktische Richtigkeit aller Antworten — LLMs können halluzinieren oder plausibel klingende, falsche Informationen produzieren
- Vollständige Resistenz gegenüber adversariellen Prompts — ein gezielter Angreifer kann unerwartete Ausgaben provozieren
- Eignung für kritische Entscheidungen — der Assistent ist für den allgemeinen Gebrauch konzipiert, nicht für regulierte oder sicherheitskritische Bereiche

---

## F4 — Wie können Kunden diese Sicherheitsaussagen überprüfen?

Technische Nachweise sind auf Anfrage für jede Aussage verfügbar:

| Aussage | Überprüfungsmethode |
|---|---|
| Keine ausgehende Datenübertragung durch das Modell | Netzwerkverkehrsaufzeichnung (Wireshark/tcpdump) während einer Live-Inferenzsitzung, ohne externe Verbindungen |
| Saubere Modellgewichte | SHA-256-Hash der GGUF-Dateien verglichen mit offiziellen Qwen-Checksums auf HuggingFace |
| Nicht ausführbare Gewichte | Quellcode-Review von llama.cpp, der bestätigt, dass GGUF nur interpretiert wird, ohne Shell-Ausführungspfad aus den Gewichten |
| Abgegrenzter MCP-Werkzeugzugriff | Review der MCP-Server-Konfiguration mit expliziten Berechtigungsgrenzen |
| Keine OS-Shell-Exposition | Bestätigung, dass llama.cpp nicht mit dem Flag `--tools all` betrieben wird, das `exec_shell_command` und Datei-I/O-Werkzeuge freigeben würde |
| Nur angebotene Werkzeuge werden ausgeführt | Code-Review, der bestätigt, dass die Anforderung eines anderen Werkzeugs nicht ausgeführt wird |

---

## F5 — Welche Risiken bleiben bestehen und wie werden sie gehandhabt?

### Verbleibende Risiken

| Risiko | Wahrscheinlichkeit | Gegenmaßnahme |
|---|---|---|
| Halluzination (falsche, aber sichere Antworten) | Mittel | Menschliche Überprüfung empfohlen; der Assistent darf nicht einzige Informationsquelle sein |
| Prompt-Injection durch adversarielle Nutzereingaben | Niedrig–Mittel | MCP-Server schränken ein, was das Modell tun kann; eine Routine wird erst gespeichert, wenn Sie sie bestätigt haben |
| Unerwartetes agentisches Verhalten | Niedrig | Kein eigener Internetzugang; nur die Werkzeuge, die Aragon anbietet |
| Modellbias oder politisch gefilterte Ausgaben | Niedrig (lokales Modell) | Keine Live-Inhaltsfilterung durch Alibaba; Modellverhalten ist nach Deployment statisch |
| GGUF-Lieferkettenkompromittierung | Sehr niedrig | Nur die offiziellen Qwen-Dateien werden verwendet; ihre Prüfsummen lassen sich mit den veröffentlichten vergleichen |

### Was in diesem Deployment kein Risiko darstellt

- **Daten nach China übertragen**: Das Modell auf dem Maestro baut selbst keine Verbindungen auf; mit AI Boost laufen die Modelle in Paris (siehe Frage 6)
- **Echtzeit-Überwachung**: Das Modell hat keine persistente Erinnerung zwischen Sitzungen, sofern nicht explizit implementiert
- **Malware in den Gewichten**: Das GGUF-Format kann keinen beliebigen Code ausführen; llama.cpp ist das einzige Laufzeitsystem

---

## F6 — AI Boost verwendet auch Qwen und DeepSeek. Können diese Modelle „nach Hause telefonieren“?

### Welche Modelle AI Boost verwendet

AI Boost ist eine Option und zunächst ausgeschaltet. Derzeit (Dezember 2026) verwendet es diese Open-Weight-Modelle:

| Aufgabe | Modell | Hersteller |
|---|---|---|
| Sprache verstehen | Whisper large v3 | OpenAI (USA) |
| Sprachbefehle, Fragen, Chat | Qwen3 235B | Alibaba Cloud (China) |
| Den Maestro prüfen und Routinen erstellen im Chat | DeepSeek V4 Flash, DeepSeek V4.1 Flash | DeepSeek (China) |

Die Modelle laufen nicht bei ihren Herstellern. **Scaleway**, ein französisches Unternehmen, betreibt sie auf eigenen Servern in Paris. Laut der [Datenschutzerklärung von Scaleway](https://www.scaleway.com/en/docs/generative-apis/reference-content/data-privacy/) haben die Hersteller der Modelle keinen Zugriff auf Ihre Daten, und Ihre Daten werden nicht zum Training der Modelle verwendet. Scaleway speichert nicht, was Sie sagen oder fragen. Nur um Fehler oder Missbrauch zu untersuchen, kann es einzelne Anfragen bis zu zwei Wochen aufbewahren.

### Warum wir sicher sind, dass kein Modell nach Hause telefoniert

Ein Modell ist eine Datei voller Zahlen. Es kann nur Text erzeugen. Es kann selbst keine Verbindung öffnen, kein Programm starten und nichts senden. Das können nur die Programme um das Modell herum, und wir haben keine Tür zum Hersteller offen gelassen:

- **Das Modell auf dem Maestro** läuft in llama.cpp, das nur Programmen auf dem Maestro selbst antwortet.
- **Die Modelle von AI Boost** laufen bei Scaleway, nach Angaben von Scaleway ohne Verbindung zu Diensten Dritter.
- **Jedes Modell erhält nur die Werkzeuge, die Aragon anbietet**, zum Beispiel für die Steuerung des Hauses, das Wetter, einen Rechner, Wikipedia oder eine Websuche. Es gibt kein Werkzeug, das Befehle oder Programme ausführt, und keines, das Dateien hochlädt.
- **Eine Routine kann eine E-Mail senden**, aber nur an Adressen, die Sie selbst eingetragen haben, und erst, nachdem Sie die Routine bestätigt haben.
- **Eine Webseite öffnen** ist das einzige Werkzeug, bei dem ein Modell die Internetadresse selbst wählt, zum Beispiel um eine Seite aus einem Suchergebnis zu lesen. Es kann Seiten nur lesen, und die Adressen von Alibaba und DeepSeek sind gesperrt. Mit AI Boost haben Sprachbefehle dieses Werkzeug nie. Der Aragon KI-Chat hat es nur, wenn Sie in diesem Chat die Werkzeuge **Aragon System** ausschalten. Die kleine KI auf dem Maestro selbst kann es verwenden, um eine Frage zu beantworten.

---

## Zusammenfassung für Kunden

Der Aragon-Assistent verwendet Qwen, ein Open-Weight-Modell, das vollständig auf lokaler Infrastruktur läuft, ohne externe Datenübertragung, solange die Option AI Boost ausgeschaltet ist. Die Bezeichnung „unsicher" in KI-Sicherheits-Benchmarks bezieht sich auf Schwächen bei Inhalts-Guardrails, die praktisch alle aktuellen LLMs teilen — nicht auf Datensicherheits- oder Überwachungsrisiken. Die lokale Deployment-Architektur eliminiert die wesentlichen Bedenken gegenüber chinesischen Modellen. Nachprüfbare technische Belege für alle Sicherheitsaussagen sind auf Anfrage erhältlich.

> **Für kritische Entscheidungen immer menschliches Urteilsvermögen einsetzen. Der Assistent ist ein Werkzeug, keine Autorität.**

