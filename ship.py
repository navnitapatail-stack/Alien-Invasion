import pygame


class Ship(pygame.sprite.Sprite):

    def __init__(self, game):

        super().__init__()

        self.screen = game.screen
        self.settings = game.settings

        # Load ship image
        # Load the ship image.
        self.image = pygame.image.load(
            "images/ship.png"
        ).convert_alpha()

        # Resize the ship image.
        self.image = pygame.transform.scale(
            self.image, (60, 40)
        )

        self.rect = self.image.get_rect()

        self.screen_rect = self.screen.get_rect()

        self.x = 0.0

        self.moving_left = False
        self.moving_right = False

        self.center_ship()

    def center_ship(self):

        self.rect.midbottom = self.screen_rect.midbottom

        self.x = float(self.rect.x)

    def update(self):

        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.ship_speed

        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.ship_speed

        self.rect.x = int(self.x)

    def draw(self):

        self.screen.blit(
            self.image,
            self.rect
        )