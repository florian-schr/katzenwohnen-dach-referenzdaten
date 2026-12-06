#!/usr/bin/env python3
"""
Katzenwohnen.de — Referenzformeln für Wohnungskatzen-Bedarfsrechner (CC BY 4.0)
1. Katzenklo-Regel (n + 1) & Jahresstreukosten
2. Täglicher Trinkwasserbedarf (45–55 ml / kg Körpergewicht abzüglich Nassfutter-Feuchte)
3. Mindest-Strukturempfehlung im DACH-Raum (DE / AT 2. THVO / CH Art. 80 TSchV)
"""


def katzenklo_anzahl(katzen_count: int) -> int:
    """Goldstandard Verhaltensmedizin: Anzahl Katzen + 1."""
    return max(2, int(katzen_count) + 1)


def trinkwasser_zusatzbedarf_ml(gewicht_kg: float, nassfutter_gramm_pro_tag: float) -> float:
    """Berechnet den täglichen Frischwasser-Zusatzbedarf (Basis 50 ml/kg, Nassfutter ~78 % Feuchte)."""
    gesamt_ml = gewicht_kg * 50.0
    aus_futter_ml = nassfutter_gramm_pro_tag * 0.78
    return round(max(40.0, gesamt_ml - aus_futter_ml), 1)


if __name__ == "__main__":
    assert katzenklo_anzahl(2) == 3
    assert trinkwasser_zusatzbedarf_ml(4.5, 200) == 69.0
    print("Katzenwohnen.de Referenzformeln selbstgetestet: OK")
