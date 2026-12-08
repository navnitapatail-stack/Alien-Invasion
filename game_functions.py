
import sys
import pygame

from bullet import Bullet
from alien import Alien


def check_events(game):

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            sys.exit()

        elif event.type == pygame.KEYDOWN:

            check_keydown_events(
                event,
                game
            )

        elif event.type == pygame.KEYUP:

            check_keyup_events(
                event,
                game
            )

        elif event.type == pygame.MOUSEBUTTONDOWN:

            mouse_x, mouse_y = pygame.mouse.get_pos()

            check_play_button(
                game,
                mouse_x,
                mouse_y
            )


def check_keydown_events(event, game):

    if event.key == pygame.K_RIGHT:

        game.ship.moving_right = True

    elif event.key == pygame.K_LEFT:

        game.ship.moving_left = True

    elif event.key == pygame.K_SPACE:

        fire_bullet(game)

    elif event.key == pygame.K_p:

        if game.stats.game_active:

            game.stats.game_paused = not game.stats.game_paused

        else:

            start_game(game)

    elif event.key == pygame.K_q:

        sys.exit()


def check_keyup_events(event, game):

    if event.key == pygame.K_RIGHT:

        game.ship.moving_right = False

    elif event.key == pygame.K_LEFT:

        game.ship.moving_left = False


def check_play_button(
    game,
    mouse_x,
    mouse_y
):

    if (
        game.button.rect.collidepoint(
            mouse_x,
            mouse_y
        )
        and not game.stats.game_active
    ):

        start_game(game)


def start_game(game):

    game.stats.reset_stats()

    game.settings.initialize_dynamic_settings()

    game.stats.game_active = True

    pygame.mouse.set_visible(False)

    game.bullets.empty()

    game.aliens.empty()

    game.ship.center_ship()

    create_fleet(game)


def fire_bullet(game):

    if (
        len(game.bullets)
        < game.settings.bullets_allowed
        and game.stats.game_active
    ):

        new_bullet = Bullet(game, game.ship)

        game.bullets.add(new_bullet)


def update_bullets(game):

    game.bullets.update()

    for bullet in game.bullets.copy():

        if bullet.rect.bottom <= 0:

            game.bullets.remove(bullet)

    check_bullet_alien_collisions(game)


def check_bullet_alien_collisions(game):

    collisions = pygame.sprite.groupcollide(

        game.bullets,

        game.aliens,

        True,

        True
    )

    if collisions:

        for aliens in collisions.values():

            game.stats.score += (
                game.settings.alien_points
                * len(aliens)
            )

        check_high_score(game)

    if not game.aliens:

        game.bullets.empty()

        game.settings.increase_speed()

        game.stats.level += 1

        create_fleet(game)


def check_high_score(game):

    if (
        game.stats.score
        > game.stats.high_score
    ):

        game.stats.high_score = (
            game.stats.score
        )

        game.stats.save_high_score()



def create_fleet(game):

    alien = Alien(game)

    alien_width = alien.rect.width

    alien_height = alien.rect.height

    available_space_x = (
        game.settings.screen_width
        - (2 * alien_width)
    )

    number_aliens_x = (
        available_space_x
        // (2 * alien_width)
    )

    available_space_y = (
        game.settings.screen_height
        - (3 * alien_height)
        - game.ship.rect.height
    )

    number_rows = 5

    for row_number in range(number_rows):

        for alien_number in range(
            number_aliens_x
        ):

            create_alien(
                game,
                alien_number,
                row_number
            )


def create_alien(
    game,
    alien_number,
    row_number
):

    alien = Alien(game)

    alien_width = alien.rect.width

    alien_height = alien.rect.height

    alien.x = (
        alien_width
        + 2 * alien_width
        * alien_number
    )

    alien.rect.x = int(alien.x)

    alien.rect.y = (
        alien_height
        + 2 * alien_height
        * row_number
    )

    game.aliens.add(alien)


def check_fleet_edges(game):

    for alien in game.aliens.sprites():

        if alien.check_edges():

            change_fleet_direction(game)

            break


def change_fleet_direction(game):

    for alien in game.aliens.sprites():

        alien.rect.y += (
            game.settings.fleet_drop_speed
        )

    game.settings.fleet_direction *= -1


def update_aliens(game):

    check_fleet_edges(game)

    game.aliens.update()

    if pygame.sprite.spritecollideany(
        game.ship,
        game.aliens
    ):

        ship_hit(game)

    check_aliens_bottom(game)


def check_aliens_bottom(game):

    screen_rect = game.screen.get_rect()

    for alien in game.aliens.sprites():

        if alien.rect.bottom >= screen_rect.bottom:

            ship_hit(game)

            break


def ship_hit(game):

    if game.stats.ships_left > 0:

        game.stats.ships_left -= 1

        game.bullets.empty()

        game.aliens.empty()

        game.ship.center_ship()

        create_fleet(game)

        pygame.time.delay(500)

    else:

        game.stats.game_active = False

        pygame.mouse.set_visible(True)
        