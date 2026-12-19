#!/usr/bin/env python3
"""Write the README example image in each README language.

One source keeps the four images identical in layout, so a change to an example
cannot reach one language and miss the others.
"""
from html import escape
from pathlib import Path
from textwrap import wrap

OUT = Path(__file__).resolve().parents[1] / "docs" / "images"
BLUE, TEAL, INK, MUTED, PALE, LINE = "#0d3280", "#006b80", "#172b46", "#506176", "#f0f5f9", "#d6e0e9"
MONO = "ui-monospace, 'Cascadia Code', Menlo, Consolas, monospace"
SANS = "'Segoe UI', Arial, sans-serif"

# The example shows a judgement about the need, which a static checker cannot make.
# The finding keeps its English keywords in every language: the skill emits them as is.
FINDING = [
    "REVIEW_REQUIRED SERVICE-EFF-001",
    "No evidence that users need figures refreshed every 5 seconds.",
    "Action: confirm the need, then update on a server event (CODE-EFF-017).",
    "Verification: usage tally, then request count.",
]
IDS = "SERVICE-EFF-001, CODE-EFF-017"
TEXTS = {
    "en": {
        "title": "Green Codex: example request, finding and closing summary",
        "note": "Illustration of the format. Results depend on the project and the available evidence.",
        "steps": ("1. You ask", "2. Codex questions the need", "3. Codex closes with an NR summary"),
        "prompt": ("$green-codex", "Add a dashboard that refreshes", "every 5 seconds."),
        "heading": "NR summary",
        "fields": (("Action", IDS + ": need checked, update on server event, no polling."),
                   ("Benefit", "No request while the figures stay the same."),
                   ("Evidence", "Idle network trace reviewed, tests passed."),
                   ("Limits", "Actual use not observed yet. Energy gain not measured.")),
    },
    "fr": {
        "title": "Green Codex : exemple de demande, de constat et de bilan de fin de tâche",
        "note": "Illustration du format. Les résultats dépendent du projet et des preuves disponibles.",
        "steps": ("1. Vous demandez", "2. Codex interroge le besoin", "3. Codex conclut par un bilan NR"),
        "prompt": ("$green-codex", "Ajoute un tableau de bord qui se rafraîchit", "toutes les 5 secondes."),
        "heading": "Bilan NR",
        "fields": (("Action", IDS + " : besoin vérifié, mise à jour sur événement serveur."),
                   ("Intérêt", "Aucune requête tant que les chiffres ne changent pas."),
                   ("Preuve", "Trace réseau au repos relue, tests passés."),
                   ("Limites", "Usage réel pas encore observé. Gain énergétique non mesuré.")),
    },
    "de": {
        "title": "Green Codex: Beispiel für Anfrage, Befund und Abschlussbilanz",
        "note": "Darstellung des Formats. Die Ergebnisse hängen vom Projekt und den verfügbaren Nachweisen ab.",
        "steps": ("1. Sie fragen", "2. Codex hinterfragt den Bedarf", "3. Codex schließt mit einer NR-Bilanz"),
        "prompt": ("$green-codex", "Füge ein Dashboard hinzu, das sich alle", "5 Sekunden aktualisiert."),
        "heading": "NR-Bilanz",
        "fields": (("Aktion", IDS + ": Bedarf geprüft, Aktualisierung per Server-Ereignis."),
                   ("Nutzen", "Keine Anfrage, solange sich die Zahlen nicht ändern."),
                   ("Nachweis", "Netzwerk-Trace im Leerlauf geprüft, Tests bestanden."),
                   ("Grenzen", "Tatsächliche Nutzung noch nicht beobachtet. Energiegewinn nicht gemessen.")),
    },
    "es": {
        "title": "Green Codex: ejemplo de solicitud, hallazgo y balance de cierre",
        "note": "Ilustración del formato. Los resultados dependen del proyecto y de las pruebas disponibles.",
        "steps": ("1. Usted pregunta", "2. Codex cuestiona la necesidad", "3. Codex cierra con un balance NR"),
        "prompt": ("$green-codex", "Añade un panel que se actualice", "cada 5 segundos."),
        "heading": "Balance NR",
        "fields": (("Acción", IDS + ": necesidad comprobada, actualización por evento del servidor."),
                   ("Beneficio", "Ninguna petición mientras las cifras no cambian."),
                   ("Prueba", "Traza de red en reposo revisada, pruebas superadas."),
                   ("Límites", "Uso real aún no observado. Ganancia energética no medida.")),
    },
}


def text(x, y, value, size=15, fill=INK, family=MONO, weight="400"):
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}">{escape(value)}</text>')


def render(lang, t):
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 620" width="960" height="620" '
        f'role="img" aria-labelledby="title" lang="{lang}">',
        f'<title id="title">{escape(t["title"])}</title>',
        f'<rect width="960" height="620" rx="10" fill="{PALE}"/>',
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
              f'<rect x="32" y="284" width="430" height="266" rx="6" fill="#ffffff" stroke="{LINE}"/>',
              f'<rect x="32" y="284" width="4" height="266" fill="#a83b00"/>']
    y = 318
    for index, line in enumerate(FINDING):
        for chunk in wrap(line, 46):
            parts.append(text(52, y, chunk, 13.5, INK, MONO, "700" if index == 0 else "400"))
            y += 22
        y += 8
    # Right column: the closing summary.
    parts += [text(498, 96, t["steps"][2], 15, TEAL, SANS, "700"),
              f'<rect x="498" y="110" width="430" height="440" rx="6" fill="#ffffff" stroke="{LINE}"/>',
              f'<rect x="498" y="110" width="4" height="440" fill="{TEAL}"/>',
              text(522, 150, t["heading"], 18, BLUE, SANS, "700")]
    y = 196
    for label, value in t["fields"]:
        parts.append(text(522, y, label, 14, TEAL, SANS, "700"))
        lines = wrap(value, 50)
        for offset, chunk in enumerate(lines):
            parts.append(text(522, y + 24 + 20 * offset, chunk, 14, INK, SANS))
        y += 24 + 20 * len(lines) + 4
        if label != t["fields"][-1][0]:
            parts.append(f'<line x1="522" y1="{y}" x2="904" y2="{y}" stroke="{LINE}"/>')
        y += 28
    parts += [text(32, 590, t["note"], 13, MUTED, SANS), "</svg>"]
    return "\n".join(parts) + "\n"


def main():
    for lang, t in TEXTS.items():
        (OUT / f"readme-examples.{lang}.svg").write_text(render(lang, t), encoding="utf-8")
    print(f"Wrote {len(TEXTS)} README example images")


if __name__ == "__main__":
    main()
