import pygame
from maze_gen import generate_maze
from entities import Player, a_star


def wrap_text(text, render_font, max_width):
    words = text.split(' ')
    lines = []
    current = ''
    for w in words:
        test = (current + ' ' + w).strip()
        if render_font.size(test)[0] <= max_width:
            current = test
        else:
            lines.append(current)
            current = w
    if current:
        lines.append(current)
    return lines


def new_round(cols, rows):
    maze, start, end = generate_maze(cols, rows)
    player = Player(start[0], start[1])
    return maze, start, end, player


def run_path_mode():
    """Startet den Path-Modus. Läuft bis der Spieler ESC drückt (-> 'menu')
    oder das Fenster schließt (-> 'quit')."""
    TILE_SIZE = 20
    COLS, ROWS = 15, 11
    STEP_DELAY = 90

    font = pygame.font.SysFont(None, 40)
    small_font = pygame.font.SysFont(None, 24)
    tiny_font = pygame.font.SysFont(None, 20)

    maze, start_pos, end_pos, player = new_round(COLS, ROWS)
    width_px = maze.shape[1] * TILE_SIZE
    height_px = maze.shape[0] * TILE_SIZE + 44
    screen = pygame.display.set_mode((width_px, height_px))
    pygame.display.set_caption("HeurekA* - Path Mode")
    clock = pygame.time.Clock()

    phase = 'player'  # 'player' -> 'replay' -> 'result'
    player_moves = 0
    player_trail = [(player.x, player.y)]

    ai_path = []
    ai_index = 0
    ai_trail = []
    last_step_time = 0

    result_message = ""
    result_quote = ""
    result_color = (255, 255, 255)

    running = True
    while running:
        now = pygame.time.get_ticks()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return 'quit'
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return 'menu'
                if event.key == pygame.K_r and phase == 'result':
                    maze, start_pos, end_pos, player = new_round(COLS, ROWS)
                    phase = 'player'
                    player_moves = 0
                    player_trail = [(player.x, player.y)]
                    ai_path = []
                    ai_index = 0
                    ai_trail = []
                elif phase == 'player':
                    moved = False
                    if event.key == pygame.K_UP:
                        moved = player.move(0, -1, maze)
                    if event.key == pygame.K_DOWN:
                        moved = player.move(0, 1, maze)
                    if event.key == pygame.K_LEFT:
                        moved = player.move(-1, 0, maze)
                    if event.key == pygame.K_RIGHT:
                        moved = player.move(1, 0, maze)

                    if moved:
                        player_moves += 1
                        player_trail.append((player.x, player.y))
                        if (player.x, player.y) == end_pos:
                            ai_path = a_star(start_pos, end_pos, maze)
                            ai_index = 0
                            ai_trail = [start_pos]
                            last_step_time = now
                            phase = 'replay'

        if phase == 'replay' and now - last_step_time >= STEP_DELAY:
            if ai_index < len(ai_path):
                ai_trail.append(ai_path[ai_index])
                ai_index += 1
                last_step_time = now
            else:
                optimal_len = len(ai_path)
                if player_moves <= optimal_len:
                    result_message = "You are as smart as a computer!"
                    result_quote = ("As Donald Knuth put it: science is what you can explain "
                                     "fully to a computer - everything else is art.")
                    result_color = (0, 220, 0)
                else:
                    result_message = "You are as smart as a human."
                    result_quote = "Humans explore before they optimize - and that's not a bad thing."
                    result_color = (255, 180, 0)
                phase = 'result'

        # Zeichnen
        screen.fill((10, 10, 10))
        for y in range(maze.shape[0]):
            for x in range(maze.shape[1]):
                color = (235, 235, 235) if maze[y, x] == 1 else (25, 25, 25)
                pygame.draw.rect(screen, color, (x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE - 1, TILE_SIZE - 1))

        pygame.draw.rect(screen, (80, 80, 255), (start_pos[0] * TILE_SIZE, start_pos[1] * TILE_SIZE, TILE_SIZE - 1, TILE_SIZE - 1))
        pygame.draw.rect(screen, (0, 200, 0), (end_pos[0] * TILE_SIZE, end_pos[1] * TILE_SIZE, TILE_SIZE - 1, TILE_SIZE - 1))

        for (tx, ty) in player_trail:
            pygame.draw.rect(screen, (150, 60, 60), (tx * TILE_SIZE + 4, ty * TILE_SIZE + 4, TILE_SIZE - 9, TILE_SIZE - 9))

        if phase == 'player':
            pygame.draw.rect(screen, (255, 0, 0), (player.x * TILE_SIZE, player.y * TILE_SIZE, TILE_SIZE - 1, TILE_SIZE - 1))
        else:
            for (ax, ay) in ai_trail:
                pygame.draw.rect(screen, (0, 180, 255), (ax * TILE_SIZE + 4, ay * TILE_SIZE + 4, TILE_SIZE - 9, TILE_SIZE - 9))

        status_y = maze.shape[0] * TILE_SIZE
        pygame.draw.rect(screen, (0, 0, 0), (0, status_y, width_px, 44))
        if phase == 'player':
            status = f"Moves: {player_moves}   -> reach the green tile   (Esc: Menü)"
        elif phase == 'replay':
            status = f"Your moves: {player_moves}   A* is showing the shortest path..."
        else:
            status = "R: neues Labyrinth   |   Esc: zurück zum Menü"
        txt = tiny_font.render(status, True, (255, 255, 255))
        screen.blit(txt, (8, status_y + 12))

        if phase == 'result':
            overlay = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 175))
            screen.blit(overlay, (0, 0))

            msg = font.render(result_message, True, result_color)
            screen.blit(msg, msg.get_rect(center=(width_px // 2, height_px // 2 - 50)))

            info = small_font.render(f"You: {player_moves} moves   |   A*: {len(ai_path)} moves", True, (255, 255, 255))
            screen.blit(info, info.get_rect(center=(width_px // 2, height_px // 2 - 12)))

            quote_lines = wrap_text(result_quote, small_font, width_px - 40)
            for i, line in enumerate(quote_lines):
                q = small_font.render(line, True, (200, 200, 200))
                screen.blit(q, q.get_rect(center=(width_px // 2, height_px // 2 + 22 + i * 24)))

            hint = tiny_font.render("Press R to try a new maze  |  Esc: Menü", True, (255, 255, 255))
            screen.blit(hint, hint.get_rect(center=(width_px // 2, height_px // 2 + 22 + len(quote_lines) * 24 + 22)))

        pygame.display.flip()
        clock.tick(60)

    return 'menu'