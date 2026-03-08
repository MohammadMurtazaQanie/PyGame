import pygame
import time
import math
from const import DARKER_BLUE, DARKER_RED, HEIGHT, LIGHT_GRAY, WHITE,WIDTH, RED, BLACK 




# TODO move responsibility to char seleciton class
characters = {
    'cube': 1,
    'triangle': 2,
    'circle': 3,
    'trapezoid': 4
}

class Player:
    def __init__(self, x, y, color, controls, character):
        self.PLAYER_SPEED = 5
        self.BULLET_SPEED = 10
        self.BULLET_SIZE = (5, 5)
        self.BOMB_SIZE = (40, 40)
        self.BOMB_SPEED = 20
        self.BOMB_GRAVITY = 0.7
        self.GRAVITY = 0.8
        self.JUMP_STRENGTH = -15
        self.PLAYER_SIZE = (50, 50)

        self.rect = pygame.Rect(x, y, *self.PLAYER_SIZE)
        self.character=character

        self.color = color
        self.controls = controls
        self.bullets = []
        self.bombs = []
        self.spikes = []
        self.direction = "right"
        self.vel_y = 0

        self.on_ground = False
        self.can_shoot = True
        self.can_bomb = True

        self.last_shot_time = 0
        self.shoot_cooldown = 0.7

        self.last_bomb_time = 0
        self.bomb_cooldown = 2

        self.last_spike_time = 0
        self.spike_cooldown = 3

        self.dashing = False
        self.dash_duration = 1.5
        self.dash_angle = 0
        self.dash_radius = 100  
        self.dash_center_x = 0
        self.dash_center_y = 0

        self.last_big_cube_time = 0
        self.big_cube_cooldown = 3
        self.big_cubes = []
        self.BIG_CUBE_SIZE = (100, 100)
        self.BIG_CUBE_SPEED = 5

        self.can_dash = False

        if character == 3:
            self.can_dash = True
            self.BULLET_SPEED = 20
            self.shoot_cooldown = 1.3
        
         # Check if character is a triangle (for placing spikes)
        if self.character == 2:  # 2 corresponds to 'triangle'
            self.can_place_spikes = True
        else:
            self.can_place_spikes = False

        self.HEIGHT = HEIGHT
        self.WIDTH = WIDTH

        # Load sound effects
        self.shoot_sound = pygame.mixer.Sound("shoot.mp3")
        self.bomb_sound = pygame.mixer.Sound("throw.mp3")
        self.big_cube_sound = pygame.mixer.Sound("big_cube.mp3")
        self.dash_sound = pygame.mixer.Sound("dash.mp3")

    def move(self, keys, platforms):
    
        if self.dashing:
            # Move the player in the dash direction
            dash_distance = 20  # Distance covered per frame during dash
            if self.direction == "right":
                self.rect.x += dash_distance
            elif self.direction == "left":
                self.rect.x -= dash_distance

            # Reduce the dash duration
            self.dash_duration -= 1
            if self.dash_duration <= 0:
                self.dashing = False  # End the dash
            return  # Skip normal movement while dashing


        if keys[self.controls['ability']] and self.can_dash and self.character == 3:
            self.dash()
            return  # Skip normal movement on dash initiation


        if keys[self.controls['ability']] and self.can_place_spikes and self.on_ground:
            self.place_spike()
            return  
        
        if keys[self.controls['ability']] and self.character == 1:  # Only for the cube character
            self.shoot_big_cube()
        
        self.vel_x = 0
        if keys[self.controls['left']]:
            self.vel_x = -self.PLAYER_SPEED
            self.direction = "left"
        if keys[self.controls['right']]:
            self.vel_x = self.PLAYER_SPEED
            self.direction = "right"

        # Jumping
        if keys[self.controls['up']] and self.on_ground:
            self.vel_y = self.JUMP_STRENGTH
            self.on_ground = False

        self.vel_y += self.GRAVITY
        
        # vertical movement
        self.rect.y += self.vel_y

        # check platform collisions for vertical movement
        self.on_ground = False
        # Check platform collisions for vertical movement
        self.on_ground = False
        for platform in platforms:
            if self.rect.colliderect(platform):
                if self.vel_y > 0:  
                    self.rect.bottom = platform.top
                    self.vel_y = 0  
                    self.can_dash = True
                    self.on_ground = True
                elif self.vel_y < 0:  
                    self.rect.top = platform.bottom
                    self.vel_y = 0

        # horizontal collision check
        self.rect.x += self.vel_x
        for platform in platforms:
            if self.rect.colliderect(platform):
                if self.vel_x > 0 & self.on_ground:  # Moving right
                    self.rect.right = platform.left
                elif self.vel_x < 0 & self.on_ground:  # Moving left
                    self.rect.left = platform.right

        # keep player within screen bounds
        self.rect.x = max(0, min(self.WIDTH - self.PLAYER_SIZE[0], self.rect.x))
        self.rect.y = max(0, min(self.HEIGHT - self.PLAYER_SIZE[1], self.rect.y))

    def draw(self, screen):
        """Draw the player and their spikes."""
        pygame.draw.rect(screen, self.color, self.rect)
        # Draw placed spikes
        for spike, spike_color in self.spikes:
            pygame.draw.rect(screen, spike_color, spike)

    def shoot_big_cube(self):
        """Shoot a big cube if the cooldown allows."""
        current_time = time.time()
        if current_time - self.last_big_cube_time >= self.big_cube_cooldown:
            offset_y = 40
            big_cube = pygame.Rect(
                self.rect.centerx, 
                self.rect.centery - offset_y, 
                *self.BIG_CUBE_SIZE
            )
            self.big_cubes.append((big_cube, self.direction))
            self.last_big_cube_time = current_time
            self.big_cube_sound.play()

    def update_big_cubes(self):
        """Update the position of the big cubes."""
        updated_big_cubes = []
        for big_cube, direction in self.big_cubes:
            if direction == "right":
                big_cube.x += self.BIG_CUBE_SPEED
            elif direction == "left":
                big_cube.x -= self.BIG_CUBE_SPEED

            # Remove the cube if it goes off-screen
            if 0 <= big_cube.x <= self.WIDTH:
                updated_big_cubes.append((big_cube, direction))
        self.big_cubes = updated_big_cubes

    def check_spike_collision(self, map_spikes, other_player_spikes):
        """Check for collisions with spikes, excluding the player's own spikes."""
        # Collisions with map's spikes
        for spike in map_spikes:
            if self.rect.colliderect(spike):
                return spike
        # Collisions with the other player's spikes
        for spike_rect, spike_points, spike_color in other_player_spikes:
            if self.rect.colliderect(spike_rect):
                return spike
        return False

    def place_spike(self):
        if self.can_place_spikes and self.last_spike_time + self.spike_cooldown < time.time():
            color = (0, 0, 0)
            if self.color == RED:
                color = DARKER_RED
            else:
                color = DARKER_BLUE

            # Adjust spike position relative to the player's position
            spike_offset_x = -15  # Adjust this for more/less spacing
            spike_offset_y = -6  # Make sure it stays slightly below the player

            if self.direction == "right":
                spike_rect = pygame.Rect(self.rect.centerx + spike_offset_x, self.rect.centery + spike_offset_y, 30, 30)
            else:  # For left-facing players
                spike_rect = pygame.Rect(self.rect.centerx - spike_offset_x - 30, self.rect.centery + spike_offset_y, 30, 30)

            # Define the triangle's visual shape (spike)
            left = spike_rect.left
            right = spike_rect.right
            top = spike_rect.top
            bottom = spike_rect.bottom
            mid_x = (left + right) // 2

            triangle_points = [
                (mid_x, top),  # Top point
                (left, bottom),  # Bottom left
                (right, bottom)  # Bottom right
            ]
            
            # Store the spike's rectangle hitbox, visual triangle points, and color
            self.spikes.append((spike_rect, triangle_points, color))

            self.last_spike_time = time.time()

    def dash(self):
        self.dash_sound.play()
        self.dashing = True
        self.dash_duration = 10  # Number of frames the dash lasts
        self.can_dash = False
        
    def shoot(self, keys):
        if keys[self.controls['shoot']] and self.last_shot_time + self.shoot_cooldown < time.time():
            bullet = pygame.Rect(self.rect.centerx, self.rect.centery, *self.BULLET_SIZE)
            self.bullets.append((bullet, self.direction))
            self.last_shot_time = time.time()
            self.shoot_sound.play()

    def update_bullets(self):
        updated_bullets = []
        for bullet, direction in self.bullets:
            if direction == "right":
                bullet.x += self.BULLET_SPEED
            elif direction == "left":
                bullet.x -= self.BULLET_SPEED

            if 0 <= bullet.x <= self.WIDTH and 0 <= bullet.y <= self.HEIGHT:
                updated_bullets.append((bullet, direction))
        self.bullets = updated_bullets

    def bomb(self, keys):
        if keys[self.controls['bomb']] and self.last_bomb_time + self.bomb_cooldown < time.time():
            # create a bomb as a Rect for its position
            bomb = pygame.Rect(self.rect.centerx - self.BOMB_SIZE[0] // 2, self.rect.centery - self.BOMB_SIZE[1] // 2, *self.BOMB_SIZE)
            # set initial velocity for the bomb
            initial_velocity_x = self.BOMB_SPEED if self.direction == "right" else -self.BOMB_SPEED
            initial_velocity_y = self.JUMP_STRENGTH  # Use jump strength for vertical throw
            self.bombs.append((bomb, initial_velocity_x, initial_velocity_y))
            self.last_bomb_time = time.time()
            self.bomb_sound.play()

    def update_bombs(self):
        updated_bombs = []
        for bomb, velocity_x, velocity_y in self.bombs:
            # update position
            bomb.x += velocity_x
            bomb.y += velocity_y
            
            # apply self.gravity to vertical velocity
            velocity_y += self.BOMB_GRAVITY
            
            # check if the bomb is still on screen
            if 0 <= bomb.x <= self.WIDTH and bomb.y <= self.HEIGHT:
                updated_bombs.append((bomb, velocity_x, velocity_y))
        
        self.bombs = updated_bombs

    def draw(self, screen):

        match self.character:
            case 2:
                left = self.rect.left
                right = self.rect.right
                top = self.rect.top
                bottom = self.rect.bottom
                mid_x = (left + right) // 2

                triangle_points = [
                    (mid_x, top),  # Top point
                    (left, bottom),  # Bottom left
                    (right, bottom)  # Bottom right
                ]
                pygame.draw.polygon(screen, self.color, triangle_points)
            case 3:
                pygame.draw.circle(screen, self.color, self.rect.center, 
                                   min(self.rect.width,
                                       self.rect.height) // 2)
            case _: 
                pygame.draw.rect(screen, self.color, self.rect)

        # Draw placed spikes
        for spike_rect, spike_points, spike_color in self.spikes:
            pygame.draw.polygon(screen, spike_color, spike_points)
        for bullet, _ in self.bullets:
            pygame.draw.rect(screen, LIGHT_GRAY, bullet)
        for bomb, _, _ in self.bombs: 
            pygame.draw.circle(screen, LIGHT_GRAY, (bomb.centerx, bomb.centery), self.BOMB_SIZE[0] // 2)

        for big_cube, _ in self.big_cubes:
            pygame.draw.rect(screen, LIGHT_GRAY, big_cube)  # Change color as desired
