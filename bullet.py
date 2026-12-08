
import pygame

class Bullet(pygame.sprite.Sprite):
    def __init__(self, game, ship):
        super().__init__()

        self.screen = game.screen
        self.settings = game.settings

        self.image = pygame.Surface(
            (self.settings.bullet_width, self.settings.bullet_height)
        )
        self.image.fill(self.settings.bullet_color)

        self.rect = self.image.get_rect()
        self.rect.midtop = ship.rect.midtop

        self.y = float(self.rect.y)

    def update(self):
        self.y -= self.settings.bullet_speed
        self.rect.y = int(self.y)