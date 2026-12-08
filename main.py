

import pygame

from settings import Settings
from game_stats import GameStats
from scoreboard import Scoreboard
from button import Button
from ship import Ship

import game_functions as gf


class AlienInvasion:

    def __init__(self):

        pygame.init()

        self.settings = Settings()

        self.screen = pygame.display.set_mode(
            (
                self.settings.screen_width,
                self.settings.screen_height
            )
        )

        pygame.display.set_caption(
            "Alien Invasion"
        )

        self.clock = pygame.time.Clock()

        self.stats = GameStats(
            self.settings
        )

        self.scoreboard = Scoreboard(
            self
        )

        self.ship = Ship(self)

        self.bullets = pygame.sprite.Group()

        self.aliens = pygame.sprite.Group()

        self.button = Button(
            self,
            "Play"
        )

        gf.create_fleet(self)

    def run_game(self):

        while True:

            gf.check_events(self)

            if (
                self.stats.game_active
                and not self.stats.game_paused
            ):

                self.ship.update()

                gf.update_bullets(self)

                gf.update_aliens(self)

            self.update_screen()

            self.clock.tick(60)

    def update_screen(self):

        self.screen.fill(
            self.settings.bg_color
        )

        self.ship.draw()

        for bullet in self.bullets.sprites():

            self.screen.blit(
                bullet.image,
                bullet.rect
            )

        for alien in self.aliens.sprites():

            self.screen.blit(
                alien.image,
                alien.rect
            )

        self.scoreboard.show_score()

        if not self.stats.game_active:

            self.button.draw_button()

        elif self.stats.game_paused:

            pause_font = pygame.font.Font(None, 60)

            pause_image = pause_font.render(
                "PAUSED",
                True,
                (30, 30, 30)
            )

            pause_rect = pause_image.get_rect()

            pause_rect.center = self.screen.get_rect().center

            self.screen.blit(
                pause_image,
                pause_rect
            )

        pygame.display.flip()


if __name__ == "__main__":

    game = AlienInvasion()

    game.run_game()




