import pygame


class Scoreboard:

    def __init__(self, game):

        self.game = game
        self.screen = game.screen
        self.settings = game.settings
        self.stats = game.stats

        # Load ship image for lives.
        self.ship_image = pygame.image.load(
            "images/ship.png" 
        ).convert_alpha()

        # Make the life ship icon smaller.
        self.ship_image = pygame.transform.scale(
            self.ship_image, (35, 25)
        )

        self.text_color = (30, 30, 30)

        self.font = pygame.font.Font(None, 32)

    def prep_score(self):

        score = round(self.stats.score, -1)

        self.score_image = self.font.render(
            f"Score: {score}",
            True,
            self.text_color
        )

        self.score_rect = self.score_image.get_rect()

        self.score_rect.right = (
            self.screen.get_rect().right - 20
        )

        self.score_rect.top = 15

    def prep_high_score(self):

        high_score = round(self.stats.high_score, -1)

        self.high_score_image = self.font.render(
            f"High Score: {high_score}",
            True,
            self.text_color
        )

        self.high_score_rect = self.high_score_image.get_rect()

        self.high_score_rect.centerx = (
            self.screen.get_rect().centerx
        )

        self.high_score_rect.top = 15

    def prep_level(self):

        self.level_image = self.font.render(
            f"Level: {self.stats.level}",
            True,
            self.text_color
        )

        self.level_rect = self.level_image.get_rect()

        self.level_rect.left = 20
        self.level_rect.top = 15

    def prep_level(self):

        self.level_image = self.font.render(
            f"Level: {self.stats.level}",
            True,
            self.text_color
        )

        self.level_rect = self.level_image.get_rect()

        self.level_rect.right = (
            self.screen.get_rect().right - 20
        )

        self.level_rect.top = (
            self.score_rect.bottom + 5
        )
    def prep_lives(self):

        self.lives_image = self.font.render(
            f"Lives: {self.stats.ships_left}",
            True,
            self.text_color
        )

        self.lives_rect = self.lives_image.get_rect()

        self.lives_rect.left = 20
        self.lives_rect.top = 50

    def show_score(self):

        self.prep_score()

        self.prep_high_score()

        self.prep_level()

        self .screen.blit(
            self.score_image,
            self.score_rect
        )

        self.screen.blit(
            self.high_score_image,
            self.high_score_rect
        )

        self.screen.blit(
            self.level_image,
            self.level_rect
        )

        # Show remaining lives as ship icons.
        for ship_number in range(self.stats.ships_left):
            x = 20 + ship_number * 45
            y = 20

        self.screen.blit(
            self.ship_image,
            (x, y)
        )

        # Show remaining lives as ship icons.
        for ship_number in range(self.stats.ships_left):
            x = 20 + ship_number * 45
            y = 20

            self.screen.blit(
            self.ship_image,
            (x, y)
            )