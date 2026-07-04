# HeurekA*

Ein kleines Python-Spiel (Pygame) zur praktischen Vertiefung von Such- und Pathfinding-Algorithmen. Entstanden als Fun-Project neben der Vorlesung "Introduction to AI".

## Über das Projekt

HeurekA* besteht aus zwei Spielmodi, die beide auf einer A*-Suche basieren:

- **Chase Mode** – Ein prozedural generierter Dungeon (rekursive Raumteilung). Ein gegnerischer NPC patrouilliert zufällig, sobald er dich entdeckt, wechselt er in den Chase-Modus und verfolgt dich mittels A*-Pathfinding. Ziel: den Ausgang erreichen, ohne gefangen zu werden.
- **Path Mode** – Ein zufällig generiertes Labyrinth (randomisierter DFS-Backtracker mit zusätzlichen Schleifen). Du versuchst, den kürzesten Weg zum Ziel selbst zu finden. Danach zeigt eine A*-Suche den tatsächlich optimalen Weg – und du siehst, wie gut deine Route im Vergleich war.

## Verwendete Konzepte

- Prozedurale Generierung (rekursive Raumteilung, randomisierter DFS-Backtracker)
- A*-Suche mit Manhattan-Distanz-Heuristik
- Einfache Zustandsmaschine (Patrol/Chase) für das Gegner-Verhalten

## Setup

**Voraussetzungen:** Python 3.10+, [pygame](https://www.pygame.org/), numpy

```bash
pip install pygame numpy
```

## Starten

```bash
python launcher.py
```

Alternativ unter Windows: `start.bat` doppelklicken.

Im Startmenü mit den Pfeiltasten oder den Zahlen `1`/`2` einen Modus wählen und mit Enter bestätigen.

## Steuerung

| Taste | Aktion |
|---|---|
| Pfeiltasten | Bewegen |
| R | Neue Runde (nach Sieg/Niederlage bzw. am Ende des Labyrinths) |
| Esc | Zurück zum Menü |

## Dateien

| Datei | Beschreibung |
|---|---|
| `launcher.py` | Startmenü, Moduswahl |
| `chase_mode.py` | Chase-Modus (Dungeon + verfolgender NPC) |
| `path_mode.py` | Path-Modus (Labyrinth + A*-Wegvergleich) |
| `dungeon_gen.py` | Prozedurale Dungeon-Generierung |
| `maze_gen.py` | Labyrinth-Generierung |
| `entities.py` | Spieler, Gegner, A*-Suche |
