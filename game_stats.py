
class GameStats:

    def __init__(self, settings):

        self.settings = settings

        self.high_score = self.load_high_score()

        self.reset_stats()

        self.game_active = False
        self.game_paused = False

    def reset_stats(self):

        self.ships_left = self.settings.ship_limit

        self.score = 0

        self.level = 1
        self.game_paused = False

    def load_high_score(self):

        try:
            with open("highscore.txt", "r") as file:
                return int(file.read())

        except (FileNotFoundError, ValueError):
            return 0

    def save_high_score(self):

        with open("highscore.txt", "w") as file:
            file.write(str(self.high_score))