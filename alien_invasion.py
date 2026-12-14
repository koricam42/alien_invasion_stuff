"""
Name: Alien Invasion
Author: Jordan Mensah
Purpose: Main module for the alien invasion game that handles the loop, displaying the window
user input events, and updating the screen
Date: 10/18/26
Source Code: https://courses.cscc.edu/ultra/courses/_238744_1/assessment/_28741609_1/overview?linkContentId=_28741609_1&courseId=_238744_1
"""
import sys
import random
from powerup import Powerup
import pygame
from settings import Settings
from game_stats import GameStats
from ship import Ship
from arsenal import ShipArsenal, EnemyArsenal
from alien import Alien
from alien_fleet import AlienFleet
from time import sleep
from button import Button
from hud import HUD

class AlienInvasion:
    """Class to manage game state and behavior"""

    def __init__(self) -> None:
        """Initalizes the game, settings, display, audio mixer, and ship"""
        pygame.init()
        self.settings = Settings()
        self.settings.initialize_dynamic_settings()
        self.EnemyArsenal = EnemyArsenal(self)
        self.powerups = pygame.sprite.Group()

        self.screen = pygame.display.set_mode(
            (self.settings.screen_w,self.settings.screen_h)
            )
        pygame.display.set_caption(self.settings.name)

        self.bg = pygame.image.load(self.settings.bg_file)
        self.bg = pygame.transform.scale(self.bg, 
            (self.settings.screen_w, self.settings.screen_h)
            )
        
        self.game_stats = GameStats(self)
        self.running = True
        self.clock = pygame.time.Clock()

        pygame.mixer.init()
        self.laser_sound = pygame.mixer.Sound(self.settings.laser_sound)
        self.laser_sound.set_volume(0.7)
        self.impact_sound = pygame.mixer.Sound(self.settings.impact_sound)
        self.impact_sound.set_volume(0.7)

        self.ship = Ship(self, ShipArsenal(self))
        self.HUD = HUD(self) 
        self.alien_fleet = AlienFleet(self)
        # self.alien_fleet.create_fleet() - Removed for now

        self.play_button = Button(self, 'Play')
        self.game_active = False 
        self.game_paused = False
        self.slow_timer = 0

    def run_game(self) -> None:
        """Starts and runs the game loop at a set frame rate"""
        while self.running:
            self._check_events()
            if self.game_active and not self.game_paused:
                self._update_slow_timer()
                self.ship.update()
                self._update_powerups()
                self.EnemyArsenal.fire_bullet()
                self.EnemyArsenal.update()
                self._check_powerup_collisons()
                self.alien_fleet.update_fleet() 
                self._check_collisons()
            self._update_screen()
            self.clock.tick(self.settings.FPS)

    def _update_slow_timer(self) -> None:
        """Updates the remaining duration of the slow-motion effect."""
        if self.slow_timer > 0:
            self.slow_timer -= 1
            if self.slow_timer == 0:
                self.settings.enemy_time_scale = 1.0
                print("Slow-motion effect ended.")

    def _update_powerups(self) -> None:
        """Spawns random falling powerups and updates their position"""
        if random.randint(1, 1000) <= 20: # Revert to 5 when testing is done
            x = random.randint(0, self.settings.screen_w - self.settings.powerup_w)

            new_powerup = Powerup(self, x)

            self.powerups.add(new_powerup)

        self.powerups.update()

        for powerup in self.powerups.copy():
            if powerup.rect.top >= self.settings.screen_h:
                self.powerups.remove(powerup)


    def _check_collisons(self) -> None:
        """Checks for collisions between the ship, aliens, and projectiles"""
        hit_alien = pygame.sprite.spritecollideany(self.ship, self.alien_fleet.fleet)
        if hit_alien:
            if self.ship.shield_active:
                hit_alien.kill()
                self.ship.deactivate_shield()
                self.HUD.update_status()
                self.impact_sound.play()
                self.impact_sound.fadeout(500)
                print("Shield absorbed a hit!")
            else:
                self._check_game_status()

        # if self.ship.check_collisions(self.alien_fleet.fleet):
        #     self._check_game_status()

        self._check_enemy_bullet_collisons()
        self._check_powerup_collisons()

        if self.alien_fleet.check_fleet_bottom():
            self._check_game_status()
            
        collisions = self.alien_fleet.check_collisons(self.ship.arsenal.arsenal)
        if collisions:
            self.impact_sound.play()
            self.impact_sound.fadeout(500)
            self.game_stats.update(collisions)
            self.HUD.update_scores()
        
        if self.alien_fleet.check_destroyed_status():
            self._reset_level()
            self.settings.increase_difficulty()
            self.game_stats.update_level()
            self.HUD.update_level()

    def _check_enemy_bullet_collisons(self) -> None:
        """Manages impacts between enemy return fire and the playerss ship"""
        hit_bullet = pygame.sprite.spritecollideany(self.ship, self.EnemyArsenal.arsenal)
        if hit_bullet:
            hit_bullet.kill()
            if self.ship.shield_active:
                self.ship.deactivate_shield()
                self.HUD.update_status()
                self.impact_sound.play()
                self.impact_sound.fadeout(500)
                print("Enemy return fire absorbed!")
            else:
                self._check_game_status()

    def _check_powerup_collisons(self) -> None:
        """Checks if the ship caught a powerup and applies its effects"""
        caught_powerup = pygame.sprite.spritecollideany(self.ship, self.powerups)
        if caught_powerup:
            if caught_powerup.type == 'shield':
                self.ship.activate_shield()
                print("Shield activated!")
            elif caught_powerup.type == 'extra_life':
                if self.game_stats.ships_left < self.settings.max_ship_count:
                    self.game_stats.ships_left += 1
                    print(f"Extra life obtained! Lives remaining: {self.game_stats.ships_left}")
                else:
                    print("You are already at max lives!")
            elif caught_powerup.type == 'slow_time':
                self.slow_timer = self.settings.time_slow_duration
                self.settings.enemy_time_scale = self.settings.time_slow_scale
                print("Slow-motion effect activated for 5 seconds!")
            else:
                self.ship.arsenal.fire_mode = caught_powerup.type
                print(f"You obtained a {caught_powerup.type} ability!")

            self.HUD.update_status()
            caught_powerup.kill()

    def _check_game_status(self) -> None:
        """Checks if the player has any lives left and updates the game state accordingly"""
        if self.game_stats.ships_left > 0:
            self.game_stats.ships_left -= 1
            print(f'Ship Hit! Lives remaining: {self.game_stats.ships_left}')
            self.ship.arsenal.fire_mode = 'normal'
            self.ship.deactivate_shield()
            self.HUD.update_status()
            self.ship._center_ship()
            self._reset_level()
            sleep(0.5)
        else:
            print("Game Over!")
            self.game_active = False
     
    def _reset_level(self) -> None: 
        """Resets the level by clearing the arsenal and alien fleet, and creating a new fleet"""
        self.ship.arsenal.arsenal.empty()
        self.EnemyArsenal.arsenal.empty()
        self.powerups.empty()
        self.alien_fleet.fleet.empty()  
        self.alien_fleet.create_fleet()

    def restart_game(self) -> None:
        """Restarts the game by reinitializing dynamic settings, resetting stats, and centering the ship""" 
        self.settings.initialize_dynamic_settings()
        self.game_stats.reset_stats()
        self.HUD.update_scores()
        self.HUD.update_level()
        self.ship.arsenal.fire_mode = 'normal'
        self.ship.deactivate_shield()
        self.HUD.update_status()
        self._reset_level()
        self.ship._center_ship()
        self.game_active = True
        self.game_paused = False
        pygame.mouse.set_visible(False)

    def _update_screen(self) -> None:
        """Redraws the screen and ship, then flips it to the new display"""
        self.screen.blit(self.bg, (0,0))
        self.ship.draw()
        for powerup in self.powerups.sprites():
            powerup.draw_powerup()
        self.EnemyArsenal.draw()
        self.alien_fleet.draw()
        self.HUD.draw()

        if not self.game_active:
            self.play_button.draw()
            pygame.mouse.set_visible(True)
        elif self.game_paused:
            self.HUD.draw_pause_screen()
            pygame.mouse.set_visible(True)

        pygame.display.flip()

    def _pause_game(self) -> None:
        """Pauses the game and displays the pause screen"""
        if self.game_active and not self.game_paused:
            self.game_paused = True
            self.ship.moving_right = False
            self.ship.moving_left = False
            pygame.mouse.set_visible(True)

    def _pause_toggle(self) -> None:
        """Toggles the pause state of the game"""
        if self.game_paused:
            self.game_paused = False
            pygame.mouse.set_visible(True)
        else:
            self._pause_game()
            
    def _check_events(self) -> None:
        """Checks for keypresses and game quit events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                self.game_stats.save_scores()
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                self._check_button_clicked()
            elif event.type == pygame.WINDOWFOCUSLOST:
                self._pause_game()

    def _check_button_clicked(self):
        """Checks if the play button was clicked and restarts the game if so"""
        mouse_pos = pygame.mouse.get_pos()
        if not self.game_active and self.play_button.check_clicked(mouse_pos):
            self.restart_game()
        
    def _check_keyup_events(self, event) -> None:
        """Responds to keypresses to stop ship movement

        Args:
            event (pygame.event): Pygame keyup event containing the released key
        """
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False


    def _check_keydown_events(self, event) -> None:
        """Responds to keypresses for movement, game exiting/pausing, and firing lasers

        Args:
            event (pygame.event): Pygame keydown event with the pressed key
        """
        if event.key == pygame.K_RIGHT and not self.game_paused:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT and not self.game_paused:
            self.ship.moving_left = True
        elif event.key == pygame.K_SPACE and self.game_active and not self.game_paused:
            if self.ship.fire():
                self.laser_sound.play() 
                self.laser_sound.fadeout(250)

        elif event.key == pygame.K_p:
            self._pause_toggle()

        elif event.key == pygame.K_q:
            self.running = False
            self.game_stats.save_scores()
            pygame.quit()
            sys.exit()

if __name__ == '__main__':
    """Creates a game instance to run the game"""
    ai = AlienInvasion()
    ai.run_game()