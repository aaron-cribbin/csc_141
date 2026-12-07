# This is my work (^_^)
# All of this is written by me
# Aaron Cribbin

import pygame

class Ship:
    def __init__(self, ai_game):
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.screen_rect = self.screen.get_rect()

        from pathlib import Path
        image_path = Path(__file__).parent / "media" / "ship.png"
        self.image = pygame.image.load(str(image_path)).convert_alpha()
        self.rect = self.image.get_rect()

        self.rect.center = self.screen_rect.center
        self.moving_right = False
        self.moving_left = False

        self.x = float(self.rect.x)

    def update(self):
        if self.moving_right:
            self.x += self.settings.ship_speed
        if self.moving_left:
            self.x -= self.settings.ship_speed
        self.x = max(0, min(self.x, self.screen_rect.width - self.rect.width))
        self.rect.x = self.x
    
    def blitme(self):
        self.screen.blit(self.image, self.rect)