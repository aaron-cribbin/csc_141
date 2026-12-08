# This is my work (^_^)
# All of this is written by me
# Aaron Cribbin

class Settings:
    def __init__(self):
        # screen settings
        self.screen_width = 1200
        self.screen_height = 800
        self.fullscreen = False
        self.bg_color = (10, 10, 30)
        self.background_image = "assignments/15_custom_game/media/background.webp"

        # ship settings
        self.ship_image = "assignments/15_custom_game/media/ship.png"
        self.ship_width = 50
        self.ship_height = 50
        self.ship_scale = 1
        self.ship_speed = 3

        # alien settings
        self.alien_image = "assignments/15_custom_game/media/alien.png"
        self.alien_width = 0.5
        self.alien_height = 0.5
        self.alien_speed = 0.75
        self.alien_direction = 1

        # bullet settings
        self.bullet_speed = 4.0
        self.bullet_width = 6
        self.bullet_height = 25
        self.bullets_allowed = 10

        # music settings
        self.music_file = "assignments/15_custom_game/media/music.wav"
        self.music_volume = 0.5
        self.gun_sound_file = "assignments/15_custom_game/media/pew.wav"