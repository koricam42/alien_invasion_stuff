"""
Name: Game Settings
Author: Jordan Mensah
Purpose: Stores game speeds, filepaths, dimensions, and configurables
Date: 10/18/26
Source Code: https://courses.cscc.edu/ultra/courses/_238744_1/assessment/_28741609_1/overview?linkContentId=_28741609_1&courseId=_238744_1
"""
from pathlib import Path  

class Settings:
    """Class to store game settings"""

    def __init__(self) -> None:
        """Initalizes the games settings and asset filepaths"""
        self.name: str = 'Alien Invasion - Track 1 Mechanics'
        self.screen_w = 1200
        self.screen_h = 800
        self.FPS = 60
        self.bg_file = Path.cwd() / 'Assets' / 'images' / 'Starbasesnow.png'
        self.difficulty_scale = 1.1
        self.scores_file = Path.cwd() / 'Assets' / 'file' / 'scores.json'

        self.ship_file = Path.cwd() / 'Assets' / 'images' / 'ship2(no bg).png'
        self.ship_w = 40
        self.ship_h = 60

        self.bullet_file = Path.cwd() / 'Assets' / 'images' / 'laserBlast.png'
        self.powerup_file = Path.cwd() / 'Assets' / 'images' / 'Asteroid Brown.png'
        self.laser_sound = Path.cwd() / 'Assets' / 'sound' / 'laser.mp3'
        self.impact_sound = Path.cwd() / 'Assets' / 'sound' / 'impactSound.mp3'

        self.alien_file = Path.cwd() / 'Assets' / 'images' / 'enemy_4.png'
        self.alien_w = 40
        self.alien_h = 40
        self.powerup_w = 40
        self.powerup_h = 40
        self.fleet_speed = 2    
        self.fleet_direction = 1  
        self.powerup_drop_speed = 2.0

        self.shield_color = (255, 0, 0)
        self.shield_thickness = 3
        self.shield_padding = 8

        self.pause_font_size = 60
        self.pause_color = (0, 0, 0, 155)  # RGBA may change later to RGB

        self.enemy_charge_time = 40
        self.enemy_charge_color = (255, 90, 40)

        self.button_w =  200
        self.button_h = 50
        self.button_color = (0,135,50)

        self.text_color = (255,255,255)
        self.hud_spread_color = (255, 215, 0)
        self.hud_inactive_color = (100, 100, 100)

        self.powerup_ring_thickness = 3
        self.powerup_ring_padding = 4
        self.powerup_colors = {
            'spread': self.hud_spread_color,
            'shield': self.shield_color,
            'extra_life': (0, 255, 0),
            'slow_time': (255, 0, 255)
        }

        self.powerup_weights = {
            'spread': 38, 
            'shield': 38,   
            'extra_life': 2, 
            'slow_time': 22 
        }

        self.time_slow_duration = self.FPS * 5
        self.time_slow_scale = 0.5

        self.max_ship_count = 6
        self.button_font_size = 48
        self.HUD_font_size = 20
        self.HUD_padding = 20
        self.hud_line_spacing = 10
        self.font_file = Path.cwd() / 'Assets' / 'Fonts' / 'Silkscreen' /'Audiowide-Regular.ttf'

    def initialize_dynamic_settings(self) -> None:
        """Initalizes settings that change throughout the game"""
        self.ship_speed = 5
        self.starting_ship_count = 3
        self.enemy_time_scale = 1.0
        
        self.bullet_speed = 7
        self.enemy_bullet_speed = 5
        self.bullet_spread_speed = 2.0

        self.bullet_amount = 5
        self.enemy_bullet_amount = 3

        self.bullet_w = 25
        self.bullet_h = 80

        self.fleet_speed = 1.5
        self.fleet_drop_speed = 25
        self.alien_points = 50

    def increase_difficulty(self) -> None:
        """Increases the speed of the game and the points for each alien"""
        self.ship_speed *= self.difficulty_scale
        self.bullet_speed *= self.difficulty_scale
        self.fleet_speed *= self.difficulty_scale
