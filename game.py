import pygame
from player import Player
from const import WIDTH, HEIGHT, RED, BLUE, WHITE, GRAY, BLACK
from map import create_level_tower, create_level_2, create_level_3, create_level_4, create_level_grid

GROUND_HEIGHT = 25
 
# TODO move responsibility to char seleciton class
characters = {
    'cube': 1,
    'triangle': 2,
    'circle': 3,
    'trapezoid': 4
}

class Game:
    def __init__(self, font, char_player1, char_player2, hp, rounds, selected_map):
        self.player1_controls = {
            'up': pygame.K_w, 'down': pygame.K_s, 'left': pygame.K_a,
            'right': pygame.K_d, 'shoot': pygame.K_c, 'bomb': pygame.K_v, 'ability': pygame.K_b
        }
        self.player2_controls = {
            'up': pygame.K_UP, 'down': pygame.K_DOWN, 'left': pygame.K_LEFT,
            'right': pygame.K_RIGHT, 'shoot': pygame.K_SLASH, 'bomb': pygame.K_PERIOD, 'ability': pygame.K_COMMA
        }
        self.player1 = Player(100, HEIGHT // 2, RED, self.player1_controls, characters[char_player1])
        self.player2 = Player(WIDTH-200, HEIGHT // 2, BLUE, self.player2_controls, characters[char_player2])

        self.current_round = 1
        self.rounds = rounds
        self.player1_rounds_won = 0
        self.player2_rounds_won = 0

        # Store initial values
        self.initial_hp = hp
        self.char_player1 = char_player1
        self.char_player2 = char_player2

        self.font = font

        self.selected_map = selected_map

        self.hit_sound = pygame.mixer.Sound("hit.wav")


        # Initialize game state
        self.reset_round()
        
        
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "QUIT"
        return "GAME"

    def reset_round(self):

        self.player1 = Player(100, HEIGHT // 2, RED, self.player1_controls, characters[self.char_player1])
        self.player2 = Player(WIDTH-200, HEIGHT // 2, BLUE, self.player2_controls, characters[self.char_player2])
        self.player1_hp = self.initial_hp
        self.player2_hp = self.initial_hp
        self.ground = pygame.Rect(0, HEIGHT - GROUND_HEIGHT, WIDTH, GROUND_HEIGHT)
        self.winner = None

        self.map = create_level_tower(WIDTH, HEIGHT)

        match self.selected_map:
            case 1:
                self.map = create_level_tower(WIDTH, HEIGHT)
            case 2:
                self.map = create_level_2(WIDTH, HEIGHT)
            case 3:
                self.map = create_level_3(WIDTH, HEIGHT)
            case 4:
                self.map = create_level_4(WIDTH, HEIGHT)
            case 5:
                self.map = create_level_grid(WIDTH, HEIGHT)
        

    def update(self):
        keys = pygame.key.get_pressed()
        self.player1.move(keys, self.map.get_platforms())
        self.player2.move(keys, self.map.get_platforms())
        self.player1.shoot(keys)
        self.player2.shoot(keys)
        self.player1.bomb(keys)
        self.player2.bomb(keys)
        self.player1.update_bullets()
        self.player2.update_bullets()
        self.player1.update_bombs()
        self.player2.update_bombs()
        self.player1.update_big_cubes()
        self.player2.update_big_cubes()

         # Check for spike collisions
        if self.player1.check_spike_collision(self.map.get_spikes(), self.player2.spikes):
            
            collided_spike = self.player1.check_spike_collision(self.map.get_spikes(), self.player2.spikes)
            # Remove the spike from the list
            if isinstance(collided_spike, tuple):  # If it's from the other player's spikes
                self.player2.spikes.remove(collided_spike)
            else:  # If it's from the map spikes
                self.map.spikes.remove(collided_spike)

            self.player1_hp -= 1
        if self.player2.check_spike_collision(self.map.get_spikes(), self.player1.spikes):
            self.hit_sound.play()
            collided_spike = self.player2.check_spike_collision(self.map.get_spikes(), self.player1.spikes)
            # Remove the spike from the list
            if isinstance(collided_spike, tuple):  # If it's from the other player's spikes
                self.player1.spikes.remove(collided_spike)
            else:  # If it's from the map spikes
                self.map.spikes.remove(collided_spike)

            self.player2_hp -= 1

            # Check big cube collisions
        if self.check_projectile_collision(self.player1, self.player2):
            self.player2_hp -= 1  
            self.hit_sound.play()
        if self.check_projectile_collision(self.player2, self.player1):
            self.hit_sound.play()
            self.player1_hp -= 1

        # Check projectile collisions and handle damage
        if self.check_projectile_collision(self.player1, self.player2):
            self.player2_hp -= 1
        if self.check_projectile_collision(self.player2, self.player1):
            self.player1_hp -= 1

        if self.player2_hp <= 0 or self.player1_hp <= 0:
            print('round won')
            if self.player2_hp <= 0:
                self.winner = "Player 1"
                self.player1_rounds_won += 1
                print('round won')
            else:
                self.winner = "Player 2"
                self.player2_rounds_won += 1

            # Determine if the game is over
            if self.current_round == self.rounds or self.player1_rounds_won > self.rounds // 2 or self.player2_rounds_won > self.rounds // 2:
                return "GAME_OVER"
            else:
                print("round over")
                self.current_round += 1
                return "ROUND_OVER"

        return "GAME"

    def draw_round_info(self, screen):
        # Draw round counter
        round_text = self.font.render(f"Round {self.current_round}/{self.rounds}", True, WHITE)
        screen.blit(round_text, (WIDTH // 2 - round_text.get_width() // 2, 20))

        # Draw score
        score_text = self.font.render(f"P1: {self.player1_rounds_won} - P2: {self.player2_rounds_won}", True, WHITE)
        screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, 50))

    def draw_hp(self, screen):
        # Player 1 HP
        player1_hp_text = self.font.render(f"P1 HP: {self.player1_hp}", True, RED)
        screen.blit(player1_hp_text, (20, 100 - player1_hp_text.get_height() - 20))
        
        # Player 2 HP
        player2_hp_text = self.font.render(f"P2 HP: {self.player2_hp}", True, BLUE)
        screen.blit(player2_hp_text, (WIDTH - player2_hp_text.get_width() - 20, 100 - player2_hp_text.get_height() - 20))


    def draw(self, screen):
        self.map.draw(screen)
        self.player1.draw(screen)
        self.player2.draw(screen)
        self.draw_round_info(screen)
        self.draw_hp(screen)  # Call the new draw_hp method
        pygame.display.flip()

        
    def round_over(self, screen):
        screen.fill(WHITE)
        round_text = self.font.render(f"Round {self.current_round} Winner: {self.winner}!", True, BLACK)
        next_round_text = self.font.render(f"Next Round: {self.current_round}/{self.rounds}", True, BLACK)
        continue_text = self.font.render("Press SPACE to continue", True, GRAY)
        
        screen.blit(round_text, (WIDTH // 2 - round_text.get_width() // 2, HEIGHT // 2 - 50))
        screen.blit(next_round_text, (WIDTH // 2 - next_round_text.get_width() // 2, HEIGHT // 2))
        screen.blit(continue_text, (WIDTH // 2 - continue_text.get_width() // 2, HEIGHT // 2 + 50))
        pygame.display.flip()
        
    def check_projectile_collision(self, player, opponent):
        hit = False

        # Create a new list for bullets that haven't hit
        remaining_bullets = []
        for bullet, direction in player.bullets:
            if opponent.rect.colliderect(bullet):
                hit = True
            else:
                remaining_bullets.append((bullet, direction))
        player.bullets = remaining_bullets

        # Create a new list for bombs that haven't hit
        remaining_bombs = []
        for bomb, vel_x, vel_y in player.bombs:
            if opponent.rect.colliderect(bomb):
                hit = True
            else:
                remaining_bombs.append((bomb, vel_x, vel_y))
        player.bombs = remaining_bombs

        # Create a new list for big cubes that haven't hit
        remaining_big_cubes = []
        for big_cube, direction in player.big_cubes:
            if opponent.rect.colliderect(big_cube):
                hit = True
            else:
                remaining_big_cubes.append((big_cube, direction))
        player.big_cubes = remaining_big_cubes

        return hit


    def game_over(self, screen):
        screen.fill(WHITE)
    
        # Determine the overall winner
        final_winner = "Player 1" if self.player1_rounds_won > self.player2_rounds_won else "Player 2"
        if self.player1_rounds_won == self.player2_rounds_won:
            final_winner = "Tie"
        
        text = self.font.render(f"Game Over - {final_winner} Wins!", True, BLACK)
        score_text = self.font.render(f"Final Score: P1 {self.player1_rounds_won}/{self.rounds} - P2 {self.player2_rounds_won}/{self.rounds}", True, BLACK)
        restart_text = self.font.render("Press R to Restart or Q to Quit", True, GRAY)
        
        screen.blit(text, (WIDTH // 2 - text.get_width() // 2, HEIGHT // 2 - 75))
        screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, HEIGHT // 2 - 25))
        screen.blit(restart_text, (WIDTH // 2 - restart_text.get_width() // 2, HEIGHT // 2 + 25))
        pygame.display.flip()
