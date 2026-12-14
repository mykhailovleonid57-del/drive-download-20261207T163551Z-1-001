import pygame
from settings import WINDOW_WIDTH, WINDOW_HEIGHT, WHITE, KEYS
from sounds import load_sounds
from keys import draw_keys, create_key_rects
from buttons import Button


def start_game():
    pass


def open_settings():
    pass


def exit_game():
    pygame.quit()


def main():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Piano")
    clock = pygame.time.Clock()
    sounds = load_sounds(KEYS)
    key_names = list(KEYS)
    key_rects = create_key_rects(len(KEYS))
    font = pygame.font.SysFont("Arial", 24)
    buttons = [Button(60, 20, 120, 40, "Settings", open_settings)]

    # Миша й клавіатура можуть одночасно тримати одну ноту.
    pressed_keys = set()
    mouse_key = None
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break

            for button in buttons:
                button.handle_event(event)

            if event.type == pygame.KEYDOWN:
                name = pygame.key.name(event.key)
                if name in sounds:
                    sounds[name].play()
                    pressed_keys.add(key_names.index(name))
            elif event.type == pygame.KEYUP:
                name = pygame.key.name(event.key)
                if name in sounds:
                    pressed_keys.discard(key_names.index(name))
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for index, rect in enumerate(key_rects):
                    if rect.collidepoint(event.pos):
                        sounds[key_names[index]].play()
                        mouse_key = index
                        break
            elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                mouse_key = None
            elif event.type == pygame.WINDOWFOCUSLOST:
                pressed_keys.clear()
                mouse_key = None

        screen.fill(WHITE)
        for button in buttons:
            button.draw(screen, font)
        active_keys = pressed_keys.copy()
        if mouse_key is not None:
            active_keys.add(mouse_key)
        draw_keys(screen, key_rects, active_keys)
        pygame.display.flip()
        clock.tick(60)

    exit_game()


if __name__ == "__main__":
    main()
