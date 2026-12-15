import pygame
import sys
import settings as sett

class Game:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Супер пупер клікер 2027 ULTRA PRO SUPER GAMING")
        self.screen = pygame.display.set_mode((sett.WIDTH, sett.HEIGHT))
        self.clock = pygame.time.Clock()
    
        # шрифт
        self.font = pygame.font.SysFont("arial", 16)
        # лічильник кліків
        self.clicks = 0
        # стан основного ігрового циклу
        self.running = True

    def load_image(self, path, size_w, size_h, pos_w, pos_h):
        # завантаження зображення 
        img = pygame.image.load(path).convert_alpha()
        # масштабування
        img = pygame.transform.scale(img, (size_w, size_h))
        # розміщення
        rect = img.get_rect(center=(pos_w, pos_h))
        # повертаємо дані
        return (img, rect)

    def event_handler(self, click_button):
        for event in pygame.event.get():
            # вихід
            if event.type == pygame.QUIT:
                self.running = False
            # клік
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if click_button[1].collidepoint(event.pos):
                    self.clicks += 1
                else:
                    self.clicks -= 1