#!/usr/bin/env python3
"""Write the README example image in each README language.

One source keeps the four images identical in layout, so a change to an example
cannot reach one language and miss the others.
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "docs" / "images"
BLUE, TEAL, INK, MUTED, PALE, LINE = "#0d3280", "#006b80", "#172b46", "#506176", "#f0f5f9", "#d6e0e9"
MONO = "ui-monospace, 'Cascadia Code', Menlo, Consolas, monospace"
SANS = "'Segoe UI', Arial, sans-serif"

# The finding keeps its English keywords in every language: the skill emits them as is.
FINDING = [
    "FAIL DB-EFF-001 at src/repository/users.sql:14",
    "SELECT * transfers unused columns for every request.",
    "Action: select the named fields required by the endpoint.",
    "Verification: query test plus an EXPLAIN plan.",
]
TEXTS = {
    "en": {
        "title": "Green Codex: example request, finding and closing summary",
        "note": "Illustration of the format. Results depend on the project and the available evidence.",
        "steps": ("1. You ask", "2. Codex reports a finding", "3. Codex closes with an NR summary"),
        "prompt": ("$green-codex", "Review this change and suggest verifiable", "eco-design improvements."),
        "heading": "NR summary",
        "fields": (("Action", "DB-EFF-001: named columns in the list query."),
                   ("Benefit", "Less data transferred on every call."),
                   ("Evidence", "Query tests passed, execution plan reviewed."),
                   ("Limits", "Energy gain not measured.")),
    },
    "fr": {
        "title": "Green Codex : exemple de demande, de constat et de bilan de fin de tâche",
        "note": "Illustration du format. Les résultats dépendent du projet et des preuves disponibles.",
        "steps": ("1. Vous demandez", "2. Codex signale un constat", "3. Codex conclut par un bilan NR"),
        "prompt": ("$green-codex", "Examine cette modification et propose des", "améliorations d'écoconception vérifiables."),
        "heading": "Bilan NR",
        "fields": (("Action", "DB-EFF-001 : colonnes nommées dans la requête de liste."),
                   ("Intérêt", "Moins de données transférées à chaque appel."),
                   ("Preuve", "Tests de la requête passés, plan d'exécution relu."),
                   ("Limites", "Gain énergétique non mesuré.")),
    },
    "de": {
        "title": "Green Codex: Beispiel für Anfrage, Befund und Abschlussbilanz",
        "note": "Darstellung des Formats. Die Ergebnisse hängen vom Projekt und den verfügbaren Nachweisen ab.",
        "steps": ("1. Sie fragen", "2. Codex meldet einen Befund", "3. Codex schließt mit einer NR-Bilanz"),
        "prompt": ("$green-codex", "Prüfe diese Änderung und schlage überprüfbare", "Verbesserungen für das Ökodesign vor."),
        "heading": "NR-Bilanz",
        "fields": (("Aktion", "DB-EFF-001: benannte Spalten in der Listenabfrage."),
                   ("Nutzen", "Weniger übertragene Daten bei jedem Aufruf."),
                   ("Nachweis", "Abfragetests bestanden, Ausführungsplan geprüft."),
                   ("Grenzen", "Energiegewinn nicht gemessen.")),
    },
    "es": {
        "title": "Green Codex: ejemplo de solicitud, hallazgo y balance de cierre",
        "note": "Ilustración del formato. Los resultados dependen del proyecto y de las pruebas disponibles.",
        "steps": ("1. Usted pregunta", "2. Codex señala un hallazgo", "3. Codex cierra con un balance NR"),
        "prompt": ("$green-codex", "Revisa este cambio y propón mejoras de", "ecodiseño verificables."),
        "heading": "Balance NR",
        "fields": (("Acción", "DB-EFF-001: columnas nombradas en la consulta de lista."),
                   ("Beneficio", "Menos datos transferidos en cada llamada."),
                   ("Prueba", "Pruebas de la consulta superadas, plan de ejecución revisado."),
                   ("Límites", "Ganancia energética no medida.")),
    },
}


def text(x, y, value, size=15, fill=INK, family=MONO, weight="400"):
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}">{escape(value)}</text>')


def render(lang, t):
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 560" width="960" height="560" '
        f'role="img" aria-labelledby="title" lang="{lang}">',
        f'<title id="title">{escape(t["title"])}</title>',
        f'<rect width="960" height="560" rx="10" fill="{PALE}"/>',
        f'<rect x="0" y="0" width="960" height="56" rx="10" fill="{BLUE}"/>',
        f'<rect x="0" y="28" width="960" height="28" fill="{BLUE}"/>',
        text(32, 36, "Green Codex", 18, "#ffffff", SANS, "700"),
    ]
    # Left column: the request, then the finding.
    parts += [text(32, 96, t["steps"][0], 15, TEAL, SANS, "700"),
              f'<rect x="32" y="110" width="430" height="116" rx="6" fill="#ffffff" stroke="{LINE}"/>',
              text(48, 142, t["prompt"][0], 15, TEAL),
              text(48, 174, t["prompt"][1], 15, INK, SANS),
              text(48, 198, t["prompt"][2], 15, INK, SANS),
              text(32, 270, t["steps"][1], 15, TEAL, SANS, "700"),
              f'<rect x="32" y="284" width="430" height="206" rx="6" fill="#ffffff" stroke="{LINE}"/>',
              f'<rect x="32" y="284" width="4" height="206" fill="#a83b00"/>']
    y = 318
    for index, line in enumerate(FINDING):
        # Long lines are split on the last space that keeps them inside the card.
        chunks = [line] if len(line) <= 46 else [line[:line.rfind(" ", 0, 46)], line[line.rfind(" ", 0, 46) + 1:]]
        for chunk in chunks:
            parts.append(text(52, y, chunk, 13.5, INK, MONO, "700" if index == 0 else "400"))
            y += 22
        y += 8
    # Right column: the closing summary.
    parts += [text(498, 96, t["steps"][2], 15, TEAL, SANS, "700"),
              f'<rect x="498" y="110" width="430" height="380" rx="6" fill="#ffffff" stroke="{LINE}"/>',
              f'<rect x="498" y="110" width="4" height="380" fill="{TEAL}"/>',
              text(522, 150, t["heading"], 18, BLUE, SANS, "700")]
    y = 196
    for label, value in t["fields"]:
        parts.append(text(522, y, label, 14, TEAL, SANS, "700"))
        cut = value.rfind(" ", 0, 44) if len(value) > 44 else len(value)
        parts.append(text(522, y + 24, value[:cut], 14, INK, SANS))
        if cut < len(value):
            parts.append(text(522, y + 44, value[cut + 1:], 14, INK, SANS))
        parts.append(f'<line x1="522" y1="{y + 58}" x2="904" y2="{y + 58}" stroke="{LINE}"/>')
        y += 76
    parts += [text(32, 530, t["note"], 13, MUTED, SANS), "</svg>"]
    return "\n".join(parts) + "\n"


def main():
    for lang, t in TEXTS.items():
        (OUT / f"readme-examples.{lang}.svg").write_text(render(lang, t), encoding="utf-8")
    print(f"Wrote {len(TEXTS)} README example images")


if __name__ == "__main__":
    main()
