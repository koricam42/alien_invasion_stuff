"""
Name: Alien Invasion
Author: Jordan Mensah
Purpose: Defines the player and enemy bullet sprites
Date: 10/18/26
Source Code: https://courses.cscc.edu/ultra/courses/_238744_1/assessment/_28741609_1/overview?linkContentId=_28741609_1&courseId=_238744_1
"""

import pygame
from pygame.sprite import Sprite
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion
    from alien import Alien

class Bullet(Sprite):
    """Class that manages fired bullets from the players ship"""
    def __init__(self, game: 'AlienInvasion', x_speed: float = 0.0) -> None:
        """Initalizes a bullet object at the current midtop position

        Args:
            game (AlienInvasion): Reference to the active alien invasion instance
            x (int): The x coordinate of the bullet.
            y (int): The y coordinate of the bullet.
        """
        super().__init__()
        self.image: pygame.Surface
        self.rect: pygame.Rect
        self.screen = game.screen
        self.settings = game.settings

        self.image = pygame.image.load(self.settings.bullet_file)
        self.image = pygame.transform.scale(
            self.image, (self.settings.bullet_w, self.settings.bullet_h)
        )

        self.rect = self.image.get_rect()

        self.rect.midtop = game.ship.rect.midtop

        self.y = float(self.rect.y)
        self.x = float(self.rect.x)
        self.x_speed = x_speed

    def update(self) -> None:
        """Moves the bullet up the screen based on currently configured bullet speed
        """
        self.y -= self.settings.bullet_speed 
        self.x += self.x_speed
        self.rect.y = self.y
        self.rect.x = self.x

    def draw_bullet(self) -> None:
        """Draws the bullet onto the screen
        """
        self.screen.blit(self.image, self.rect)

class EnemyBullet(Sprite):
    """Class that manages fired bullets from the alien fleet"""

    def __init__(self, game: 'AlienInvasion', alien: 'Alien') -> None:
        """Initalizes a bullet object at the current midbottom position

        Args:
            game (AlienInvasion): Reference to the active alien invasion instance
            alien (Alien): The alien sprite the fires the bullet
        """

        super().__init__()
        self.image: pygame.Surface
        self.rect: pygame.Rect
        self.screen = game.screen
        self.settings = game.settings

        self.image = pygame.image.load(self.settings.bullet_file)
        self.image = pygame.transform.scale(self.image, (self.settings.bullet_w, self.settings.bullet_h))

        self.rect = self.image.get_rect()

        self.rect.midtop = alien.rect.midbottom
        self.y = float(self.rect.y)
    
    def update(self) -> None:
        """Moves the bullet down the screen based on currently configured bullet speed"""
        self.y += self.settings.enemy_bullet_speed * self.settings.enemy_time_scale
        self.rect.y = self.y

    def draw_bullet(self) -> None:
        """Draws the bullet onto the screen"""
        self.screen.blit(self.image, self.rect)




        