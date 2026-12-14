"""
Name: Heads Up Display
Author: Jordan Mensah
Purpose: Defines the head up display for the game, including score, level, and ship status
Date: 12/12/26
Source Code: https://courses.cscc.edu/ultra/courses/_238744_1/assessment/_28741609_1/overview?linkContentId=_28741609_1&courseId=_238744_1
"""
import pygame.font
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion


class HUD:
    """Class to manage the heads up display for the game"""

    def __init__(self, game: 'AlienInvasion') -> None:
        """Function to initialize the HUD with the game instance"""
        self.game = game
        self.settings = game.settings
        self.screen = game.screen
        self.boundaries = game.screen.get_rect()
        self.game_stats = game.game_stats
        self.font = pygame.font.Font(self.settings.font_file,
            self.settings.HUD_font_size)
        self.padding = self.settings.HUD_padding
        self.line_spacing = self.settings.hud_line_spacing
        self.update_scores()
        self._setup_life_image()
        self.update_level()
        self.update_status()
        self._setup_pause_screen()

    def _setup_life_image(self) -> None:
        """Sets up the life image for the HUD"""
        self.life_image = pygame.image.load(self.settings.ship_file)
        self.life_image = pygame.transform.scale(self.life_image, 
            (self.settings.ship_w, self.settings.ship_h))
        self.life_rect = self.life_image.get_rect()

    def _setup_pause_screen(self) -> None:
        """Sets up the pause screen for the HUD"""
        self.pause_overlay = pygame.Surface((self.settings.screen_w, self.settings.screen_h), pygame.SRCALPHA)

        self.pause_overlay.fill(self.settings.pause_color)

        pause_font = pygame.font.Font(self.settings.font_file, self.settings.pause_font_size)
        
        self.pause_title = pause_font.render('PAUSED', True, (255, 255, 255))

        self.pause_title_rect = self.pause_title.get_rect(center=self.boundaries.center)

        self.pause_hint = self.font.render('Press P to Resume', True, (255, 255, 255))

        self.pause_hint_rect = self.pause_hint.get_rect(midtop=(self.boundaries.centerx, self.pause_title_rect.bottom + self.padding))

    def draw_pause_screen(self) -> None:
        """Draws the pause screen to the screen"""
        self.screen.blit(self.pause_overlay, (0, 0))
        self.screen.blit(self.pause_title, self.pause_title_rect)
        self.screen.blit(self.pause_hint , self.pause_hint_rect)

    def update_scores(self) -> None:
        """Updates the score, hi-score, and max score images"""
        self._update_score()
        self._update_hi_score()
        self._update_max_score()

    def _update_score(self) -> None:
        """Updates the score image"""
        score_str = f'Score: {self.game_stats.score: ,.0f}'
        self.score_image = self.font.render(score_str, True,
            self.settings.text_color, None)
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.boundaries.right - self.padding
        self.score_rect.top = self.score_rect.bottom + self.padding

    def _update_max_score(self) -> None:
        """Updates the max score image"""
        max_score_str = f'Max Score: {self.game_stats.max_score: ,.0f}'
        self.max_score_image = self.font.render(max_score_str, True,
            self.settings.text_color, None)
        self.max_score_rect = self.max_score_image.get_rect()
        self.max_score_rect.right = self.boundaries.right - self.padding
        self.max_score_rect.top = self.padding

    def _update_hi_score(self) -> None:
        """Updates the high score image"""
        hi_score_str = f'High Score: {self.game_stats.hi_score: ,.0f}'
        self.hi_score_image = self.font.render(hi_score_str, True,
            self.settings.text_color, None)
        self.hi_score_rect = self.hi_score_image.get_rect()
        self.hi_score_rect.midtop = (self.boundaries.centerx, self.padding)

    def update_level(self) -> None:
        """Updates the score image"""
        level_str = f'Level: {self.game_stats.level: ,.0f}'
        self.level_image = self.font.render(level_str, True,
            self.settings.text_color, None)
        self.level_rect = self.level_image.get_rect()
        self.level_rect.left = self.padding
        self.level_rect.top = self.life_rect.bottom + self.padding

    def update_status(self) -> None:
        """Updatess indicators for the ship's status for the shield and firing mode"""
        self._update_weapon()
        self._update_shield()

    def _update_weapon(self) -> None:
        """Renders players active firing mode"""
        fire_mode = self.game.ship.arsenal.fire_mode
        color = (self.settings.hud_spread_color if fire_mode == 'spread' else self.settings.text_color)
        weapon_str = f'Weapon: {fire_mode.title()}'
        self.weapon_image = self.font.render(weapon_str, True, color, None)
        self.weapon_rect = self.weapon_image.get_rect()
        self.weapon_rect.right = self.boundaries.centerx - self.padding
        self.weapon_rect.top = self.hi_score_rect.bottom + self.line_spacing

    def _update_shield(self) -> None:
        """Renders whether players shield is active or not"""
        shield_active = self.game.ship.shield_active
        status = 'Active' if shield_active else 'Inactive'
        color = (self.settings.hud_spread_color if shield_active else self.settings.hud_inactive_color)
        shield_str = f'Shield: {status}'
        self.shield_image = self.font.render(shield_str, True, color, None)
        self.shield_rect = self.shield_image.get_rect()
        self.shield_rect.left = self.boundaries.centerx + self.padding
        self.shield_rect.top = self.hi_score_rect.bottom + self.line_spacing

    def _draw_lives(self) -> None:
        """Draws the life images to the screen"""
        current_x = self.padding
        current_y = self.padding
        for life_number in range(self.game_stats.ships_left):
            self.screen.blit(self.life_image, (current_x, current_y))
            current_x += self.life_rect.width + self.padding

    def draw(self) -> None:
        """Draws the score, hi-score, and max score to the screen"""
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.max_score_image, self.max_score_rect)
        self.screen.blit(self.hi_score_image, self.hi_score_rect)
        self.screen.blit(self.level_image, self.level_rect)
        self.screen.blit(self.weapon_image, self.weapon_rect)
        self.screen.blit(self.shield_image, self.shield_rect)
        self._draw_lives()
