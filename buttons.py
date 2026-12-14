import pygame as py
from settings import BLACK, GREY, WHITE


class Button:
    def __init__(self, x, y, width, height, text, action=None):
        self.rect = py.Rect(x, y, width, height)
        self.text = text
        self.action = action

    def draw(self, screen, font):
        color = WHITE if self.rect.collidepoint(py.mouse.get_pos()) else GREY
        py.draw.rect(screen, color, self.rect)
        py.draw.rect(screen, BLACK, self.rect, 2)
        label = font.render(self.text, True, BLACK)
        screen.blit(label, label.get_rect(center=self.rect.center))

    def handle_event(self, event):
        if event.type == py.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos) and self.action:
                self.action()
