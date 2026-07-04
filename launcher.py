import sys
import pygame

from chase_mode import run_chase_mode
from path_mode import run_path_mode

pygame.init()

WIDTH, HEIGHT = 520, 420
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("HeurekA*")

title_font = pygame.font.SysFont(None, 68)
option_font = pygame.font.SysFont(None, 34)
desc_font = pygame.font.SysFont(None, 22)
hint_font = pygame.font.SysFont(None, 20)

MODES = [
    {
        "key": "1",
        "name": "Chase Mode",
        "desc": "Entkomme dem A*-gesteuerten Gegner und finde den Ausgang.",
        "run": run_chase_mode,
    },
    {
        "key": "2",
        "name": "Path Mode",
        "desc": "Finde den Weg durchs Labyrinth und miss dich mit A*.",
        "run": run_path_mode,
    },
]

selected = 0
clock = pygame.time.Clock()


def draw_menu():
    screen.fill((14, 14, 20))

    title = title_font.render("HeurekA*", True, (255, 255, 255))
    screen.blit(title, title.get_rect(center=(WIDTH // 2, 80)))

    subtitle = desc_font.render("Zwei Spielmodi, ein Algorithmus: A*", True, (140, 140, 150))
    screen.blit(subtitle, subtitle.get_rect(center=(WIDTH // 2, 118)))

    for i, mode in enumerate(MODES):
        y = 190 + i * 90
        is_selected = (i == selected)
        color = (255, 210, 0) if is_selected else (220, 220, 220)
        prefix = "> " if is_selected else "   "

        line = option_font.render(f"{prefix}{mode['key']}.  {mode['name']}", True, color)
        screen.blit(line, line.get_rect(center=(WIDTH // 2, y)))

        desc_line = desc_font.render(mode["desc"], True, (130, 130, 140))
        screen.blit(desc_line, desc_line.get_rect(center=(WIDTH // 2, y + 28)))

    hint = hint_font.render(
        "Pfeiltasten / Zahlen wählen, Enter startet, Esc beendet", True, (110, 110, 120)
    )
    screen.blit(hint, hint.get_rect(center=(WIDTH // 2, HEIGHT - 28)))


def launch(index):
    """Startet den gewählten Modus. Nach Rückkehr wird das Menü-Fenster
    wiederhergestellt, außer der Modus meldet 'quit'."""
    result = MODES[index]["run"]()
    if result == 'quit':
        return False
    pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("HeurekA*")
    return True


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            elif event.key == pygame.K_UP:
                selected = (selected - 1) % len(MODES)
            elif event.key == pygame.K_DOWN:
                selected = (selected + 1) % len(MODES)
            elif event.key == pygame.K_RETURN:
                running = launch(selected)
            elif event.key == pygame.K_1:
                selected = 0
                running = launch(0)
            elif event.key == pygame.K_2:
                selected = 1
                running = launch(1)

    draw_menu()
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()