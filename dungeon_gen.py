import numpy as np

def create_corridor(dungeon, x1, y1, x2, y2):
    # Grabe horizontal
    dungeon[y1, min(x1, x2):max(x1, x2) + 1] = 1
    # Grabe vertikal
    dungeon[min(y1, y2):max(y1, y2) + 1, x2] = 1

def generate_dungeon(width=30, height=20, iterations=3):
    dungeon = np.zeros((height, width), dtype=int)
    rooms = [(1, 1, width-2, height-2)]
    
    for _ in range(iterations):
        new_rooms = []
        for (x, y, w, h) in rooms:
            if w > 8 and h > 8:
                split = np.random.choice(['h', 'v'])
                if split == 'h':
                    mid = h // 2
                    new_rooms.append((x, y, w, mid))
                    new_rooms.append((x, y + mid, w, h - mid))
                else:
                    mid = w // 2
                    new_rooms.append((x, y, mid, h))
                    new_rooms.append((x + mid, y, w - mid, h))
            else:
                new_rooms.append((x, y, w, h))
        rooms = new_rooms
        
    # 1. Räume zeichnen
    for (x, y, w, h) in rooms:
        dungeon[y+1:y+h-1, x+1:x+w-1] = 1
    
    # 2. Korridore zwischen den Räumen graben
    for i in range(len(rooms) - 1):
        r1 = rooms[i]
        r2 = rooms[i+1]
        # Mittelpunkt von Raum 1
        x1, y1 = r1[0] + r1[2]//2, r1[1] + r1[3]//2
        # Mittelpunkt von Raum 2
        x2, y2 = r2[0] + r2[2]//2, r2[1] + r2[3]//2
        create_corridor(dungeon, x1, y1, x2, y2)
        
    return dungeon


def find_farthest_point(dungeon, start_x, start_y):
    """BFS von der Startposition aus, um den am weitesten entfernten
    begehbaren Punkt zu finden. Wird als Ziel-/Exit-Kachel benutzt."""
    from collections import deque

    height, width = dungeon.shape
    visited = {(start_x, start_y)}
    queue = deque([(start_x, start_y, 0)])
    farthest = (start_x, start_y)
    max_dist = 0

    while queue:
        x, y, dist = queue.popleft()
        if dist > max_dist:
            max_dist = dist
            farthest = (x, y)
        for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < width and 0 <= ny < height and dungeon[ny, nx] == 1 and (nx, ny) not in visited:
                visited.add((nx, ny))
                queue.append((nx, ny, dist + 1))

    return farthest

# Testlauf
map_data = generate_dungeon()
print(map_data)