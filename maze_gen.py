import numpy as np
import random


def generate_maze(cols=15, rows=11, loop_factor=0.12):
    """Erzeugt ein Labyrinth via randomisiertem DFS-Backtracker (garantiert
    einen Weg von Start zu Ziel), und öffnet danach zufällig ein paar
    zusätzliche Wände, sodass Schleifen und mehrere mögliche Wege entstehen.
    A* findet trotzdem zuverlässig den kürzesten davon.

    loop_factor: Wahrscheinlichkeit (0-1), mit der eine übrig gebliebene
    Wand zwischen zwei benachbarten Zellen zusätzlich geöffnet wird.
    0 = perfektes Labyrinth (nur ein Weg), höhere Werte = mehr Alternativrouten.

    Rückgabe: (maze, start, end)
      - maze: 2D-numpy-Array, 1 = begehbar, 0 = Wand (gleiches Format wie
        das dungeon-Grid aus dungeon_gen.py)
      - start, end: (x, y)-Tupel
    """
    width = cols * 2 + 1
    height = rows * 2 + 1
    maze = np.zeros((height, width), dtype=int)

    visited = [[False] * cols for _ in range(rows)]
    stack = [(0, 0)]
    visited[0][0] = True
    maze[1, 1] = 1

    while stack:
        cx, cy = stack[-1]
        neighbors = []
        for dx, dy in [(0, -1), (0, 1), (-1, 0), (1, 0)]:
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < cols and 0 <= ny < rows and not visited[ny][nx]:
                neighbors.append((nx, ny, dx, dy))

        if neighbors:
            nx, ny, dx, dy = random.choice(neighbors)
            # Wand zwischen den beiden Zellen "aufbrechen"
            maze[cy * 2 + 1 + dy, cx * 2 + 1 + dx] = 1
            maze[ny * 2 + 1, nx * 2 + 1] = 1
            visited[ny][nx] = True
            stack.append((nx, ny))
        else:
            stack.pop()

    # Zusätzliche Wände zufällig einreißen -> Schleifen / Alternativwege,
    # ohne die Grundstruktur (alle Zellen erreichbar) zu zerstören.
    for cy in range(rows):
        for cx in range(cols):
            if cx + 1 < cols:
                wx, wy = cx * 2 + 2, cy * 2 + 1
                if maze[wy, wx] == 0 and random.random() < loop_factor:
                    maze[wy, wx] = 1
            if cy + 1 < rows:
                wx, wy = cx * 2 + 1, cy * 2 + 2
                if maze[wy, wx] == 0 and random.random() < loop_factor:
                    maze[wy, wx] = 1

    start = (1, 1)
    end = (cols * 2 - 1, rows * 2 - 1)
    return maze, start, end