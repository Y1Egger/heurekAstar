import pygame
import numpy as np
from dungeon_gen import generate_dungeon, find_farthest_point
from entities import Player, QEnemy


def new_game():
    """Generiert einen neuen Dungeon inkl. Spieler, Gegner und Exit-Kachel."""
    dungeon = generate_dungeon()
    floor_positions = np.argwhere(dungeon == 1)

    start_pos = floor_positions[0]
    player = Player(start_pos[1], start_pos[0])

    exit_x, exit_y = find_farthest_point(dungeon, player.x, player.y)

    enemy_pos = floor_positions[len(floor_positions) // 2]
    enemy = QEnemy(enemy_pos[1], enemy_pos[0], vision_range=6)

    return dungeon, floor_positions, player, enemy, (exit_x, exit_y)


def run_chase_mode():
    """Startet den Chase-Modus. Läuft bis der Spieler ESC drückt (-> 'menu')
    oder das Fenster schließt (-> 'quit')."""
    TILE_SIZE = 20
    screen = pygame.display.set_mode((30 * TILE_SIZE, 20 * TILE_SIZE))
    pygame.display.set_caption("HeurekA* - Chase Mode")
    font = pygame.font.SysFont(None, 48)
    small_font = pygame.font.SysFont(None, 28)
    tiny_font = pygame.font.SysFont(None, 20)

    dungeon, floor_positions, player, enemy, exit_pos = new_game()
    clock = pygame.time.Clock()
    game_state = 'playing'  # 'playing', 'won', 'lost'

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return 'quit'
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return 'menu'
                if event.key == pygame.K_r and game_state != 'playing':
                    dungeon, floor_positions, player, enemy, exit_pos = new_game()
                    game_state = 'playing'
                elif game_state == 'playing':
                    moved = False
                    if event.key == pygame.K_UP:
                        moved = player.move(0, -1, dungeon)
                    if event.key == pygame.K_DOWN:
                        moved = player.move(0, 1, dungeon)
                    if event.key == pygame.K_LEFT:
                        moved = player.move(-1, 0, dungeon)
                    if event.key == pygame.K_RIGHT:
                        moved = player.move(1, 0, dungeon)

                    if moved:
                        enemy.step(player.x, player.y, dungeon, floor_positions)

                        if abs(enemy.x - player.x) + abs(enemy.y - player.y) <= 1:
                            game_state = 'lost'
                        elif player.x == exit_pos[0] and player.y == exit_pos[1]:
                            game_state = 'won'

        # Zeichnen
        screen.fill((0, 0, 0))

        for y in range(20):
            for x in range(30):
                color = (255, 255, 255) if dungeon[y, x] == 1 else (50, 50, 50)
                pygame.draw.rect(screen, color, (x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE - 1, TILE_SIZE - 1))

        pygame.draw.rect(
            screen, (0, 200, 0),
            (exit_pos[0] * TILE_SIZE, exit_pos[1] * TILE_SIZE, TILE_SIZE - 1, TILE_SIZE - 1)
        )

        enemy_color = (255, 140, 0) if enemy.state == 'chase' else (0, 0, 255)
        pygame.draw.rect(screen, (255, 0, 0), (player.x * TILE_SIZE, player.y * TILE_SIZE, TILE_SIZE - 1, TILE_SIZE - 1))
        pygame.draw.rect(screen, enemy_color, (enemy.x * TILE_SIZE, enemy.y * TILE_SIZE, TILE_SIZE - 1, TILE_SIZE - 1))

        hint = tiny_font.render("Esc: zurück zum Menü", True, (150, 150, 150))
        screen.blit(hint, (6, 20 * TILE_SIZE - 20))

        if game_state != 'playing':
            overlay = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 160))
            screen.blit(overlay, (0, 0))

            if game_state == 'won':
                msg, color = "DU HAST GEWONNEN!", (0, 220, 0)
            else:
                msg, color = "GAME OVER", (220, 0, 0)

            text = font.render(msg, True, color)
            screen.blit(text, text.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2 - 15)))

            sub_hint = small_font.render("R: neues Spiel   |   Esc: zurück zum Menü", True, (255, 255, 255))
            screen.blit(sub_hint, sub_hint.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2 + 25)))

        pygame.display.flip()
        clock.tick(60)

    return 'menu'