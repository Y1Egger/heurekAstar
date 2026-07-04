import heapq
import random


class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def move(self, dx, dy, dungeon):
        # Prüfen, ob das Ziel eine Wand (0) oder Boden (1) ist
        if dungeon[self.y + dy, self.x + dx] == 1:
            self.x += dx
            self.y += dy
            return True
        return False


def heuristic(a, b):
    # Manhattan-Distanz: passt zur Bewegung (nur 4 Richtungen, keine Diagonalen)
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def a_star(start, goal, dungeon):
    """A*-Suche auf dem Dungeon-Grid. Gibt den Pfad (ohne Start, inkl. Ziel)
    als Liste von (x, y)-Tupeln zurück, oder [] wenn kein Pfad existiert.

    Im Vergleich zu einer reinen BFS sucht A* nicht gleichmäßig in alle
    Richtungen, sondern bevorzugt Knoten, die (laut Heuristik) näher am Ziel
    liegen. Das macht die Suche auf größeren Karten deutlich effizienter,
    liefert aber (mit einer zulässigen Heuristik wie Manhattan-Distanz auf
    einem Grid ohne Diagonalbewegung) trotzdem den kürzesten Weg.
    """
    height, width = dungeon.shape
    open_heap = [(heuristic(start, goal), start)]
    open_set = {start}
    came_from = {}
    g_score = {start: 0}

    while open_heap:
        _, current = heapq.heappop(open_heap)
        open_set.discard(current)

        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.reverse()
            return path

        cx, cy = current
        for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            nx, ny = cx + dx, cy + dy
            neighbor = (nx, ny)
            if 0 <= nx < width and 0 <= ny < height and dungeon[ny, nx] == 1:
                tentative_g = g_score[current] + 1
                if tentative_g < g_score.get(neighbor, float('inf')):
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g
                    f_score = tentative_g + heuristic(neighbor, goal)
                    if neighbor not in open_set:
                        heapq.heappush(open_heap, (f_score, neighbor))
                        open_set.add(neighbor)

    return []  # kein Pfad gefunden


class QEnemy:
    def __init__(self, x, y, vision_range=6):
        self.x = x
        self.y = y
        self.vision_range = vision_range
        self.state = 'patrol'          # 'patrol' oder 'chase'
        self.patrol_target = None

    def _distance_to_player(self, player_x, player_y):
        return heuristic((self.x, self.y), (player_x, player_y))

    def _update_state(self, player_x, player_y):
        dist = self._distance_to_player(player_x, player_y)
        # Kleine Hysterese (vision_range + 2 zum "verlieren"), damit der
        # Zustand nicht bei jedem Zug zwischen chase/patrol hin- und herflackert.
        if dist <= self.vision_range:
            self.state = 'chase'
        elif dist > self.vision_range + 2:
            self.state = 'patrol'

    def step(self, player_x, player_y, dungeon, floor_positions):
        """Führt EINEN Zug aus. Soll pro Spielerzug genau einmal aufgerufen werden."""
        self._update_state(player_x, player_y)

        if self.state == 'chase':
            goal = (player_x, player_y)
        else:
            # Patrouille: zufälliges Bodenfeld als Ziel wählen, bis es erreicht ist
            if self.patrol_target is None or (self.x, self.y) == self.patrol_target:
                idx = random.randrange(len(floor_positions))
                fy, fx = floor_positions[idx]
                self.patrol_target = (int(fx), int(fy))
            goal = self.patrol_target

        path = a_star((self.x, self.y), goal, dungeon)
        if path:
            self.x, self.y = path[0]