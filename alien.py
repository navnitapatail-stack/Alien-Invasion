
import pygame
import os

class Alien(pygame.sprite.Sprite):

    def __init__(self, game):

        super().__init__()

        self.screen = game.screen

        self.settings = game.settings

        image_path = os.path.join(
            os.path.dirname(__file__),
            "images",
            "alien.png"
        )

        self.image = pygame.image.load(image_path)

        self.image = pygame.transform.scale(
          self.image,
         (70, 55)
        )
        

        self.rect = self.image.get_rect()

        self.rect.x = self.rect.width

        self.rect.y = self.rect.height

        self.x = float(self.rect.x)

    def check_edges(self):

        screen_rect = self.screen.get_rect()

        if self.rect.right >= screen_rect.right:
            return True

        if self.rect.left <= 0:
            return True

        return False

    def update(self):

        self.x += (
            self.settings.alien_speed
            * self.settings.fleet_direction
        )

        self.rect.x = int(self.x)