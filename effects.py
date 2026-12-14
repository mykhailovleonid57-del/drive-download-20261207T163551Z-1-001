import pygame
from settings import GREY, BLACK


def draw_key_effect(screen, rect, is_pressed=False):
    color = (135, 206, 250) if is_pressed else GREY
    pygame.draw.rect(screen, color, rect, border_radius=8)
    pygame.draw.rect(screen, BLACK, rect, 2, border_radius=8)
