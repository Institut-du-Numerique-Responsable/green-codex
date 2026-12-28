<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Institut-du-Numerique-Responsable/.github/main/profile/assets/inr-logo-horizontal-blanc.svg">
    <img src="https://raw.githubusercontent.com/Institut-du-Numerique-Responsable/.github/main/profile/assets/inr-logo-horizontal-couleur.svg" alt="Institut du Numérique Responsable" width="300">
  </picture>
</p>

# Green Codex

[English](README.md) | [Français](README.fr.md) | **Deutsch** | [Español](README.es.md)

[![Release](https://img.shields.io/github/v/release/Institut-du-Numerique-Responsable/green-codex?sort=semver&label=release&color=0d3280)](https://github.com/Institut-du-Numerique-Responsable/green-codex/releases)
[![Validation](https://github.com/Institut-du-Numerique-Responsable/green-codex/actions/workflows/validate.yml/badge.svg)](https://github.com/Institut-du-Numerique-Responsable/green-codex/actions/workflows/validate.yml)
[![Rules](https://img.shields.io/badge/rules-388%20IDs-006b80)](green-codex/references/sources.md)
[![Built for Codex](https://img.shields.io/badge/built%20for-Codex-0d3280)](https://learn.chatgpt.com/docs/build-skills)
[![Languages](https://img.shields.io/badge/docs-EN%20%7C%20FR%20%7C%20DE%20%7C%20ES-506176)](#green-codex)
[![License](https://img.shields.io/badge/license-Apache--2.0%20%2B%20CC%20BY%204.0%20%2B%20CC%20BY--SA%204.0-506176)](LICENSE)
[![Website](https://img.shields.io/badge/website-green--codex-006b80)](https://institut-du-numerique-responsable.github.io/green-codex/en/)
[![INR](https://img.shields.io/badge/INR-Institut%20du%20Num%C3%A9rique%20Responsable-0d3280)](https://institutnr.org/)

Green Codex ist ein Skill für Codex. Er wendet Green IT und die Praktiken des Numérique
Responsable (verantwortungsvolle Digitalisierung) an, während Sie Software und digitale Dienste
entwerfen, programmieren, prüfen oder auditieren.

Er überführt die Vorgaben aus RGESN, GR491, Opquast und RGAA in einen Arbeitsablauf für Codex:
die zur Aufgabe passenden Regeln auswählen, eine konkrete Änderung vorschlagen und jedes
Ergebnis mit seinem Nachweis berichten. Das Institut du Numérique Responsable (INR) pflegt den
Skill. Die Website des INR stellt den Ansatz vor (auf Französisch):
[Écoconcevoir avec un assistant de code](https://institutnr.org/ecoconcevoir-avec-un-assistant-de-code).

![Beispiel für eine Anfrage, einen Befund und die abschließende NR-Bilanz mit Green Codex](docs/images/readme-examples.de.svg)

Das aktuelle Paket trägt die Version `1.1.0` (siehe [`VERSION`](VERSION) und das
[Änderungsprotokoll](CHANGELOG.md), beide auf Englisch).

## Schnellstart

Für eine Erstinstallation unter macOS oder Linux, mit bereits installiertem Git und Codex,
klonen Sie dieses Repository und öffnen Sie dessen Wurzelverzeichnis:

```bash
git clone https://github.com/Institut-du-Numerique-Responsable/green-codex.git
cd green-codex
```

Kopieren Sie das Verzeichnis `green-codex` in Ihr persönliches Skill-Verzeichnis. Wenn das Ziel
bereits existiert, folgen Sie den Aktualisierungsschritten weiter unten; führen Sie die Kopie
der Erstinstallation nicht in eine bestehende Installation aus.

```bash
mkdir -p ~/.agents/skills
cp -R green-codex ~/.agents/skills/green-codex
```

Prüfen Sie die Kopie mit `ls ~/.agents/skills/green-codex/SKILL.md`. Schreiben Sie in Codex CLI
oder in der IDE-Erweiterung `$green-codex` in Ihre Anfrage. Codex kann den Skill auch
selbstständig auswählen, wenn die Anfrage zu seiner Beschreibung passt. Erscheint der Skill
nicht, starten Sie Codex neu. Die
[offizielle Dokumentation](https://learn.chatgpt.com/docs/build-skills) (auf Englisch) nennt
`~/.agents/skills` als Suchpfad für persönliche Skills.

Eine erste Anfrage:

```text
$green-codex
Prüfen Sie diesen Pull Request auf verantwortungsvolle Digitalpraxis. Nennen Sie
die Dateien, die Nachweise und die noch ausstehenden Prüfungen.
```

Sehen Sie sich die [50-sekündige Installationsanleitung im Video](https://institut-du-numerique-responsable.github.io/green-codex/en/#installation-video)
(auf Englisch) an oder lesen Sie das Transkript auf derselben Seite.

### Eine bestehende Installation aktualisieren

Verschieben Sie im Ordner des geklonten Repositorys die alte Version vor der Kopie aus dem
Skill-Ordner. Wählen Sie für die Sicherung einen noch freien Namen.

```bash
git pull
mv ~/.agents/skills/green-codex ~/green-codex-backup
cp -R green-codex ~/.agents/skills/green-codex
```

Übernehmen Sie Ihre lokalen Änderungen aus der Sicherung und starten Sie Codex anschließend
neu. Der Pfad des optionalen Hooks bleibt gleich. Die
[Website](https://institut-du-numerique-responsable.github.io/green-codex/en/#maintain)
(auf Englisch) behandelt außerdem den Hook, die statische Prüfung und die Deinstallation.

Der Leitfaden für Anwender und Mitwirkende liegt auf [Englisch](docs/guide/en/index.md) und
[Französisch](docs/guide/fr/index.md) vor.

## Beispielanfragen

| Sie fragen | Green Codex tut Folgendes |
| --- | --- |
| `$green-codex` Prüfen Sie diese Änderung. | Wählt die Regeln aus, die zu den geänderten Dateien passen, und meldet Befunde mit Datei, Zeile und Nachweis. |
| `$green-codex` Auditieren Sie diesen Dienst auf Ökodesign. | Beginnt mit dem Bedarf und der tatsächlichen Nutzung (3U), nennt die bewerteten Familien, die Ausschlüsse und die Nachweislücken. |
| `$green-codex` Füge ein Dashboard hinzu, das sich alle 5 Sekunden aktualisiert. | Fragt zuerst, was den Bedarf belegt, schlägt dann eine Aktualisierung per Server-Ereignis anstelle von Polling vor und benennt, was zu messen ist. |
| `$green-codex` Prüfen Sie diesen KI-Support-Agenten anhand der Charta für verantwortungsvolle KI. | Ermittelt die betroffenen Verpflichtungen, die fehlenden Nachweise und die Tests, ohne etwas zu ändern. |
| `$green-codex` Vergleichen Sie diese beiden Bildformate für unsere Seiten. | Legt vor jeder Aussage einen Referenzwert und eine funktionelle Einheit fest und meldet einen nicht gemessenen Gewinn als unbekannt. |

Ein Befund behält dieses Format, das auf Englisch bleibt:

```text
REVIEW_REQUIRED SERVICE-EFF-001 at docs/specs/dashboard.md:12
No evidence that users need figures refreshed every 5 seconds.
Action: confirm the need, then update on a server event instead of polling (CODE-EFF-017).
Verification: usage tally on the current page, then request count before and after.
```

Diese Abwägung steht vor dem Code. Eine statische Prüfung liest Muster in Dateien; der Skill
wägt den Bedarf, die Zielkonflikte und die fehlenden Nachweise ab und überlässt Ihnen die
Entscheidung.

## Was der Skill abdeckt

- Ökodesign digitaler Dienste und von Software;
- Effizienz bei Energie, Daten, Speicher, Netzwerk und Infrastruktur;
- barrierefreie und resiliente Benutzeroberflächen;
- verantwortungsvoller Einsatz von KI, einschließlich Modellgröße, Kontext, Caching und
  Datenminimierung;
- 15 Praktiken für die verantwortungsvolle Nutzung von Codex zu Kontext, Briefings, dauerhaften
  Vorgaben, Verifikation und angemessenem Rechenaufwand;
- nachweisbasierte Audits mit Schweregrad, Konfidenz und Verifikationsschritten;
- Nutzen des Dienstes, Langlebigkeit der Geräte, inklusiver Zugang, Außerbetriebnahme und
  Rebound-Effekte;
- reproduzierbare Messung, die Ressourcen-Proxys, Energie und modellierte Umweltauswirkungen
  trennt.

Der Katalog ordnet außerdem Vorgaben für Serverless- und Edge-Deployments, mobile und
Offline-First-Dienste, IoT und eingebettete Systeme, verteilte Systeme, NoSQL und
Datenplattformen zu sowie für diese Sprachen und Frameworks: Java, Kotlin, Scala, Rust, C, C++,
C#, Swift, Go, Python, JavaScript, TypeScript, PHP, Ruby, Julia, Nim, Zig, Shell, SQL, PL/SQL,
HTML, CSS, React, Vue, Angular, Svelte, Preact, Astro und Solid. Die Erkennung grenzt die
Prüfung ein; sie macht nicht jede Regel auf jede Datei anwendbar.

Der Katalog enthält 388 Projektkennungen. Codex liest nur die Abschnitte, die eine Aufgabe
benötigt.

| Familie | Kennungen | Anzahl |
| --- | --- | ---: |
| [Technische Regeln](green-codex/references/rules.md) | `SERVICE-*`, `CODE-*`, `API-*`, `WEB-*`, `DB-*`, `INFRA-*`, `OPS-*`, `NET-*`, `HW-*`, `AI-EFF-*`, `MEASURE-*`, `ARCH-*`, `LANG-*` | 221 |
| [Token-Sparsamkeit](green-codex/references/token-sobriety.md) | `NR-TOK-*` | 30 |
| [Verantwortungsvolle Nutzung von Codex](green-codex/references/usage-practices.md) | `USAGE-CODEX-*` | 15 |
| [Charta für verantwortungsvolle KI](green-codex/references/responsible-ai-charter.md) | `AI-CHARTER-*` | 10 |
| [NR-Charta](green-codex/references/nr-charter.md) | `NR-CHARTER-*` | 5 |
| [BP-AIR](green-codex/references/air-practices.md) | `AIR-*` | 18 |
| [Reifegrad der Stakeholder](green-codex/references/stakeholder-maturity.md) | `STAKE-*` | 48 |
| [RIA31](green-codex/references/ria31.md) | `RIA-*` | 41 |

Diese Kennungen gehören zu diesem Projekt. Sie leiten die Regelzuordnung und die
Entwicklungsarbeit; sie sind weder offizielle Kriteriennummern noch eine Konformitätsbewertung.
Herkunft und Grenzen der Abdeckung stehen im
[Quellenverzeichnis](green-codex/references/sources.md) (auf Englisch).

## Wie die Regeln angewendet werden

Green Codex bezeichnet keine Sprache, kein Framework, keinen Cloud-Anbieter und keine Datenbank
als von Natur aus „grün“. Die Praktiken betreffen die Art, wie eine Technologie entworfen,
konfiguriert und betrieben wird: zuerst nützliche Funktionen, dann weniger CPU- und
Speicherarbeit, weniger Anfragen und Bytes, begrenzter Speicherplatz, Barrierefreiheit,
Sicherheit und ein dokumentierter Lebenszyklus.

Bei Verwendung des Skills geht Codex in dieser Reihenfolge vor:

1. **Den Umfang ermitteln.** Codex bestimmt Lebenszyklusphase, Auswirkungen auf die Nutzenden,
   Datenflüsse, Arbeitslast und Technologien aus Quelldateien, Manifesten, Lockfiles und
   Laufzeitkonfiguration.
2. **Die Regeln zuordnen.** Codex wendet die universellen Regeln und jede relevante Familie aus
   [`green-codex/references/rules.md`](green-codex/references/rules.md) an. Ein React-Projekt
   erhält sowohl `LANG-JS-*` als auch `LANG-REACT-*`; SQL und PL/SQL erhalten ihre jeweiligen
   Regelsätze.
3. **Vorgaben in Maßnahmen überführen.** Für jede anwendbare Regel schlägt Codex eine konkrete
   Änderung vor oder bestätigt, dass die aktuelle Implementierung angemessen ist: Paginierung
   begrenzen, ungenutzte zurückgegebene Spalten entfernen, N+1-Abfragen verhindern, große
   Dateien streamen, Wiederholungsversuche begrenzen, Medien verzögert laden oder eine
   Aufbewahrungsfrist für Daten festlegen.
4. **Nachweise verlangen.** Jede bewertete anwendbare Regel wird als `PASS`, `FAIL` oder
   `REVIEW_REQUIRED` gemeldet, mit Datei und Zeile (oder einem Nachweis aus dem Dienst), der
   Auswirkung, dem Schweregrad, der Konfidenz und einer Verifikationsmethode wie Test,
   Benchmark, Abfrageplan, Allokationsprofil, Netzwerk-Trace oder SCI-Schätzung.
5. **Verantwortungsvolle Abwägungen wahren.** Keine Optimierung darf Sicherheit, Korrektheit,
   Barrierefreiheit, Resilienz, Datenschutz oder die Bedürfnisse der Nutzenden schwächen. Ein
   Sprachwechsel, ein Cloud-Umzug oder ein kleineres Modell wird nur empfohlen, wenn der Nutzen
   für die reale Arbeitslast belegt ist.

Gezielte Änderungen erhalten gezielte Prüfungen; vollständige Audits dokumentieren zusätzlich
Abdeckung und Ausschlüsse. Ausgewählte RGESN-Zuordnungen sind mit ihrer Ausgabe in der
[Kriterienreferenz](green-codex/references/criteria.md) festgehalten; daraus ergibt sich keine
formale Konformität.

## Leitfäden für besondere Anforderungen

Wählen Sie diese Referenzen passend zur bewerteten Aufgabe aus; sie sind keine Checkliste, die
vollständig abzuarbeiten ist.

### Dienstgestaltung mit den 3U

Beginnen Sie die Bewertung eines Dienstes mit [dem 3U-Leitfaden](green-codex/references/three-u.md):
**utile** (nützlich: nützliche Ergebnisse und Korrekturaufwand mit dem aktuellen Prozess
vergleichen), **utilisé** (genutzt: die reale Nutzung beobachten, wenn der Bedarf auftritt) und
**utilisable** (nutzbar: die selbstständige Erledigung von Aufgaben beobachten, einschließlich
barrierefreier Interaktion). Einige vergleichbare Aufgaben, eine freiwillige Nutzungszählung
und beobachtete Nutzungspfade genügen für den Einstieg in diese Bewertung. Vereinbaren Sie
Kriterien für den Dienst; es gibt weder ein allgemeingültiges Adoptionsziel noch eine
Gesamtpunktzahl. Ohne Nutzungsnachweis bleibt die tatsächliche Adoption `REVIEW_REQUIRED`.

### Verantwortungsvolle KI

Bei KI-Arbeiten wendet Green Codex die Charta für verantwortungsvolle KI von INR/ISIT über
[eine eigene Referenz](green-codex/references/responsible-ai-charter.md) an. Sie ordnet die
sechzehn Verpflichtungen der Charta vier Achsen zu: Menschen, Inklusion und Ethik, Vertrauen
sowie Umweltverantwortung. Zehn `AI-CHARTER-*`-Regeln behandeln die ersten drei Achsen; die
bestehenden KI- und Messregeln decken Frugalität und Lebenszyklus ab. Die vollständige Charta
bleibt eine Referenz für einschlägige Fragen oder ein ausdrückliches Charta-Audit und ist keine
verpflichtende Checkliste für jede KI-Aufgabe.

Die tägliche Anwendung richtet sich nach der Aufgabe: Daten- und Werkzeugberechtigungen bei
einem KI-Agenten prüfen, die Offenlegung der Quellen bei einem Chatbot, die menschliche
Aufsicht bei riskanten Entscheidungen oder die Beteiligung und Schulung der Beschäftigten bei
einer Einführung am Arbeitsplatz. Ein Hilfsprogramm ohne KI löst kein Organisationsaudit aus.

Einige Produktverhalten lassen sich automatisch testen: Mandantentrennung, Umgehung von
Freigaben, Retrieval-Fehler und Ressourcenbudgets. Barrierefreie Nutzungspfade erfordern
zusätzlich manuelle Prüfungen; Verpflichtungen zu Beteiligung, Schulung und Beschaffung
erfordern Nachweise von Menschen. Bestandene Tests zertifizieren niemals eine Organisation oder
die Einhaltung des AI Act. Der [Evaluationskatalog](evals/README.md) enthält sieben
Charta-Szenarien, darunter eine Kontrolle dagegen, eine kleine, sachfremde Aufgabe zu einem
Charta-Audit auszuweiten.

### NR-Charta, Architektur, Stakeholder und RIA31

- [NR-Charta](green-codex/references/nr-charter.md): fünf Achsen, übersetzt in konkrete
  Erwartungen an Programmiersprachen und an Aufgaben in natürlicher Sprache.
- [BP-AIR](green-codex/references/air-practices.md): Architekturentscheidungen, angepasst aus
  18 Praxisblättern (fiches) der Quelle.
- [Reifegrad der Stakeholder](green-codex/references/stakeholder-maturity.md): Nachweisanfragen
  auf Grundlage von 48 Fragen der Quelle, ohne die offizielle Bewertungsmethode wiederzugeben.
- [RIA31](green-codex/references/ria31.md): Anpassungen von 41 Fragen, die auf der Quellwebsite
  erfasst wurden; die Referenz erklärt den Unterschied zum älteren Dokument mit 31 Fragen.
  RIA31 ist von der KI-Verordnung der EU zu unterscheiden.

Eine anwendbare Prüfung ohne Nachweis bleibt `REVIEW_REQUIRED`. Generierte Dokumente können
weder menschliche Entscheidungen noch die tatsächliche Adoption in einer Organisation belegen.

### Sparsamkeit von Codex selbst

Die [Regeln zur Token-Sparsamkeit](green-codex/references/token-sobriety.md) umfassen NR-TOK-001
bis NR-TOK-030 für Codex. Sie legen verbindliche Schutzmaßnahmen, Standardempfehlungen,
fähigkeitsabhängige Maßnahmen und einen knappen Sitzungsbericht fest. Weniger Tokens und
weniger unnötige Aufrufe verringern den Verarbeitungsaufwand für dasselbe Ergebnis, solange die
Qualität erhalten bleibt. Einsparungen bei Tokens und Kosten erfordern vergleichbare Messungen;
sie belegen keine Umwelteinsparungen, denn diese hängen vom Modell, von der Infrastruktur und
von der Nutzung ab.

Der [Anwendungsleitfaden für Codex](green-codex/references/codex-token-sobriety.md) dokumentiert
gezielte Suchen, veraltete Nachweise, Kompaktierung, Cache, Delegation an Agenten,
Abnahmekriterien und Messgrenzen, mit offiziellen Quellen und einem durchgerechneten Beispiel.

Betrifft die Aufgabe Codex selbst, wendet der Skill die 15 vom Projekt verfassten Praktiken in
[`green-codex/references/usage-practices.md`](green-codex/references/usage-practices.md) an:
relevanter Anfangskontext, Forks und Aufgabengrenzen, bewusste Kompaktierung, die gepflegte
Code-Karte, vollständige Briefings, begrenzte Delegation, dauerhafte Projektvorgaben,
angemessene Verifikation, Wahl von Modell und Reasoning-Stufe, begründete Parallelarbeit und
minimale nicht interaktive Läufe.

### Ausdrucksregeln

Green Codex wendet [Regeln für Ausdruck und Commit-Nachrichten](green-codex/references/expression.md)
in jeder Sprache an. Der Skill enthält eine Kurzfassung für Chat-Antworten und lädt diese
Referenz, bevor er Text schreibt, der bestehen bleibt. Es handelt sich um redaktionelle
Konventionen des Projekts; die tatsächlichen Ausgaben erfordern eine manuelle Durchsicht.

## Messung und Nachweise

Lesen Sie für Vergleiche oder Umweltaussagen das Protokoll
[`measurement.md`](green-codex/references/measurement.md). Es definiert die nützliche Aufgabe
und die funktionelle Einheit, den gleichwertigen Referenzwert, die Messgrenze, die
Lastbedingungen, die Unsicherheit und die Abwägungen über den Lebenszyklus. Ressourcen-Proxys,
Token-Zahlen, Latenz und Kosten sind keine direkten CO2-Messungen. Wo die SCI-Methode anwendbar
ist, hält der Bericht betriebliche und eingebettete Anteile, Faktoren, Allokation, Zeitraum und
Unsicherheit fest; fehlende Nachweise bleiben `REVIEW_REQUIRED`.

Gemeldete Energie- oder CO2-Gewinne sind niemals allgemeingültige Versprechen. Eine Messung
muss Arbeitslast, Referenzwert, Umgebung, Methode, Dauer und Unsicherheit angeben. Kann eine
gehostete CI keine verlässlichen Energiedaten liefern, meldet der Skill `REVIEW_REQUIRED` und
erfindet kein Ergebnis.

## Prüfungen und Werkzeuge

### NR-Bilanz am Aufgabenende

Eine Aufgabe, die mindestens eine Regel anwendet oder bewertet, endet mit einer knappen
Erläuterung der durchgeführten NR-Maßnahmen, mit Regel-IDs, Nutzen für die Nutzenden,
Nachweisen und offenen Prüfungen. Eine einfache Antwort ohne anwendbare Regel benötigt keine
Bilanz. Verwenden Sie für die Automatisierung `green-codex/scripts/nr_summary.py` mit einem
aktuellen Aufgabenprotokoll und einem ausdrücklichen Scan-Umfang. Das Skript validiert das
Protokoll und führt die drei statischen Prüfungen erneut aus; die übrigen Regeln zertifiziert
es nicht. Siehe
[Protokollformat, Befehl und Hook-Integration](green-codex/references/closing-summary.md).

Ein optionaler nativer Hook prüft die Struktur der Bilanz und fordert höchstens eine Korrektur
an. Er wird nach einem `$green-codex`-Aufruf oder bei einer bereits begonnenen Bilanz aktiv;
das Zitieren einer Regel-ID löst ihn nicht aus. Installieren Sie ihn ausdrücklich aus dem
dauerhaften Skill-Verzeichnis, prüfen Sie dann seine beiden Einträge in Codex unter `/hooks`
und stufen Sie sie als vertrauenswürdig ein; das Kopieren des Skills allein aktiviert ihn
nicht. Der verlinkte Leitfaden beschreibt Erkennungsgrenzen, Installation, Verifikation und
Deinstallation.

### Automatisierte Sparsamkeitsprüfungen

Das Repository enthält einen statischen Prüfer ohne Abhängigkeiten für Anti-Patterns mit hoher
Konfidenz. Er meldet SQL `SELECT *`, automatische Medienwiedergabe und unbegrenztes
JavaScript-Polling, jeweils mit Datei und Zeile. Bei `SELECT table.*` und bei `SELECT * FROM`
in einer Zeichenkette in Go, Java, JavaScript, Kotlin, PHP, Python, Ruby, Rust, Scala oder
TypeScript verlangt er eine Durchsicht, ohne fehlzuschlagen. Er bleibt bewusst konservativ: Ein
Scan ohne Befund ist keine Konformitätsaussage, und Leistung, Energie, Barrierefreiheit und
Architektur erfordern weiterhin gezielte Tests oder Messungen.

```bash
python3 green-codex/scripts/test_sobriety.py
python3 green-codex/scripts/check_sobriety.py --path .
python3 green-codex/scripts/check_sobriety.py --path . --format json
```

Dieselben Prüfungen laufen im GitHub-Actions-Workflow `validate`. Projektspezifische
Schwellenwerte und zusätzliche Regeln sollten nur mit einem Regressionstest und dokumentierten
Nachweisen hinzugefügt werden.

## Grenzen

Green Codex ist ein wiederverwendbarer Leitfaden für die Entwicklung. Er ersetzt weder die
offiziellen Referenzrahmen noch ein formales Konformitätsaudit, und er misst weder Energie noch
CO2. Das Projekt hält geprüfte Ausgaben fest, wo dies relevant ist; Teams sollten die aktuellen
Versionen prüfen und ihre eigenen Nachweise dokumentieren, bevor sie eine formale Aussage
treffen.

Die 3U beginnen mit einem bestätigten Bedarf. Technische KI-Arbeit nutzt die Effizienzregeln;
die Abschnitte der Charta werden für ausdrückliche Bewertungen oder erkannte Risiken gelesen.
Bei einfachen Änderungen kann eine Sichtprüfung genügen; Benchmarks klären wesentliche
Unsicherheiten. Regel-Aliasse erhalten bestehende Kennungen, ohne doppelte Befunde zu verlangen.

Der Scanner nimmt direkte SQL-Existenzprüfungen von den Befunden zu übermäßiger Projektion aus.
JSX/TSX-Kommentare und Beispiele in Zeichenketten werden maskiert; Medien in Templates
erfordern eine Durchsicht, weil dieser Scanner kein JavaScript/Vue-Compiler ist. Ein Scan ohne
Befund kann nicht das gesamte Laufzeitverhalten belegen.

Die Evaluationsausgabe trennt `FORMAT` von `SEMANTIC`. Schlüsselworttreffer allein validieren
niemals eine Argumentation; `--strict-format` verlangt zusätzlich wörtliche Kennungen und
Begriffe. Siehe die [Evaluationsanleitung](evals/README.md) und das
[Audit- und Korrekturprotokoll](docs/audit-skill-2026-09-14.md).

## Enthaltene Dateien

- `green-codex/SKILL.md`: Arbeitsablauf und Entscheidungshilfen;
- `green-codex/agents/openai.yaml`: UI-Metadaten für die Skill-Erkennung;
- `green-codex/references/rules.md`: vollständige Regeln für Frontend, Backend, Daten,
  Barrierefreiheit, Webqualität, verantwortungsvolle KI, moderne Architekturen, Betrieb sowie
  sprach- und frameworkspezifische Vorgaben;
- `green-codex/references/criteria.md`: kompakte Kriterienübersicht und Nachweis-Checkliste;
- `green-codex/references/measurement.md`: Vergleichsprotokoll, Nachweisstufen und CO2-Grenzen;
- `green-codex/references/three-u.md`: kleine praktische Tests für Nutzen, tatsächliche Nutzung
  und Nutzbarkeit;
- `green-codex/references/responsible-ai-charter.md`: Rückverfolgbarkeit zur Charta, tägliche
  Maßnahmen und Nachweisanforderungen;
- `green-codex/references/usage-practices.md`: 15 vom Projekt verfasste, an Codex angepasste
  Praktiken, mit offiziellen Quellen für Codex-spezifische Mechanismen;
- `green-codex/references/closing-summary.md`: Protokollformat, Befehl und Integrationsgrenzen;
- `green-codex/references/sources.md`: Quellenverzeichnis und Herkunftslücken;
- `green-codex/references/reuse-rights.md`: Namensnennung und Bedingungen der Weiterverwendung;
- `green-codex/scripts/check_sobriety.py`: konservative statische Prüfungen für ausgewählte
  Anti-Patterns mit hoher Konfidenz;
- `green-codex/scripts/nr_summary.py`: validiert Aufgabenprotokolle und erzeugt die abschließende
  NR-Bilanz;
- `green-codex/scripts/nr_hook.py`: optionale native Prüfung der Bilanz; Installation mit
  `scripts/install_nr_hook.py` aus dem installierten Skill-Verzeichnis, danach Freigabe in Codex
  unter `/hooks`;
- `green-codex/scripts/run_evals.py`: getrennte Formatprüfungen und an einen Hash gebundene
  semantische Reviews;
- `evals/cases.json`: realistische Szenarien zur Verhaltensevaluation;
- `evals/README.md`: Verfahren zur Ausführung der Evaluationen auf gespeicherten Codex-Antworten;
- `docs/green-claude-mapping.md` (außerhalb des installierten Pakets): Zuordnung zwischen den
  277 Regeln von Green Claude 1.5.0 und den Kennungen von Green Codex, mit dem Status jeder
  Regel;
- `scripts/render-readme-examples.py`: schreibt das Beispielbild dieser Seite in jeder Sprache.

## Mitwirken

Verwenden Sie den Skill für Audits, Code-Reviews, Architekturentscheidungen und
Implementierungsarbeit. Befunde müssen beobachtete Nachweise von Empfehlungen unterscheiden und
dürfen Sicherheit, Korrektheit, Barrierefreiheit oder Resilienz nicht für eine Umweltbewertung
opfern.

Issues und Pull Requests sind im [GitHub-Repository](https://github.com/Institut-du-Numerique-Responsable/green-codex)
willkommen. Lesen Sie vor einem Beitrag [CONTRIBUTING.md](CONTRIBUTING.md),
[SECURITY.md](SECURITY.md) und [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

Führen Sie vor der Veröffentlichung von Änderungen den Smoke-Test des Pakets und den
Skill-Validator von Codex aus:

```bash
python3 green-codex/scripts/test_skill.py
python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py green-codex
```

Dieses README liegt auf Englisch, Französisch, Deutsch und Spanisch vor. Eine Änderung an einer
Datei muss in die drei anderen übernommen werden; `scripts/check-metadata.py` vergleicht ihre
Abschnitte, lokalen Links und Codeblöcke.

### Release-Prozess

Die Version steht in `VERSION` und muss mit dem Release-Tag (`vX.Y.Z`) übereinstimmen. Führen
Sie beide Validierungsbefehle aus, aktualisieren Sie `CHANGELOG.md` und erstellen Sie aus dem
Tag ein GitHub-Release. Die bei jedem Pull Request ausgeführten Prüfungen stehen im
CI-Workflow.

## Lizenz und Quellen

Code und Testskripte stehen unter der Apache-2.0-Lizenz. Dokumentation und Regelinhalte sind
unter [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) verfügbar, mit Ausnahme der
ausdrücklich gekennzeichneten Anpassungen unter
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Siehe [LICENSE](LICENSE) und
[LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0).

Die von Caveman inspirierten und daraus angepassten Referenzen zur Token-Sparsamkeit stehen
unter der Apache-2.0-Lizenz. Die
[Namensnennung Dritter](green-codex/references/third-party-attributions.md) nennt das
Urheberrecht von Julius Brussee, die Änderungen des INR, die Unabhängigkeit und die Grenzen der
Herkunftsangaben.

Der Skill enthält abgegrenzte Anpassungen der NR-Charta (5 Achsen), von BP-AIR (18
Praxisblätter), des Leitfadens zum Reifegrad der Stakeholder (48 Fragen) und des online
veröffentlichten RIA31 (41 sichtbare Fragen). Jede Anweisung verweist auf ihre Quelle und nennt
eine Maßnahme und einen Nachweis. Die Anpassungen von BP-AIR, des Stakeholder-Leitfadens und
von RIA31 stehen ausdrücklich unter CC BY-SA 4.0; eine Umformulierung hebt die Lizenzbedingungen
der Quelle nicht auf. Siehe die [Rechte zur Weiterverwendung](green-codex/references/reuse-rights.md)
und das
[vollständige Quellenverzeichnis mit den Herkunftslücken](green-codex/references/sources.md).

- [RGESN](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- [GR491](https://gr491.isit-europe.org/)
- [Opquast](https://checklists.opquast.com/fr/qualite-numerique/)
- [RGAA](https://accessibilite.numerique.gouv.fr/)
- [Charta für verantwortungsvolle KI, INR/ISIT](https://charter.isit-europe.org/charte-ia/?lang=fr_FR)
- [SCI-Spezifikation](https://sci.greensoftware.foundation/)
- [Befehlsreferenz der Codex CLI](https://developers.openai.com/codex/cli/reference)
- [Codex-Leitfaden zu `AGENTS.md`](https://developers.openai.com/codex/guides/agents-md)
- [Prompting-Leitfaden von OpenAI](https://learn.chatgpt.com/docs/prompting)
- [Best Practices von OpenAI](https://learn.chatgpt.com/guides/best-practices)
- [Modell-Leitfaden von OpenAI](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-5.5)

## Team

Ein Kernteam am Institut du Numérique Responsable (INR) pflegt Green Codex:

| Name | GitHub | Rolle |
|------|-------|------|
| Guillaume Gallon | [@gridboy](https://github.com/gridboy) | Maintainer |
| Guillaume Bourgeois | [@bourgeoisguillaume01-glitch](https://github.com/bourgeoisguillaume01-glitch) | Maintainer |
| Vincent Courboulay | [@vincentcourboulay](https://github.com/vincentcourboulay) | Maintainer |

Die vollständige Liste der Mitwirkenden steht in [AUTHORS.md](AUTHORS.md).

## Website

Die Projektwebsite wird aus [`docs/`](docs/) veröffentlicht, mit einer leichtgewichtigen,
barrierefreien Landingpage, strukturierten Metadaten, einer Sitemap, `robots.txt` und einer
Zusammenfassung `llms.txt` für Suchmaschinen und KI-Assistenten. Sie ist auf Französisch und
Englisch verfügbar:

- Französisch: <https://institut-du-numerique-responsable.github.io/green-codex/>
- Englisch: <https://institut-du-numerique-responsable.github.io/green-codex/en/>
