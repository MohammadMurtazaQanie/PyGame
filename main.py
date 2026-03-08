# main.py
import pygame
import sys
from game import Game
from menu import Menu
from const import HEIGHT, WIDTH, FPS
from character_selection import CharacterSelection
from settings import Settings

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN)
pygame.display.set_caption("2-Player Shooting Game")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

class GameState:
    def __init__(self):
        self.state = "MENU"
        self.menu = Menu(font)
        self.game = None
        self.character_selection = CharacterSelection(screen, font)
        self.current_music = None  # Keep track of current music
        
        # Load and start menu music initially
        self.play_music("menu_music.mp3")

    def play_music(self, music_file):
        """Helper function to play music only if it's not already playing."""
        if self.current_music != music_file:
            pygame.mixer.music.load(music_file)
            pygame.mixer.music.set_volume(1)  # Adjust volume
            pygame.mixer.music.play(-1)  # Loop the music
            self.current_music = music_file  # Update the current music

    def update_music(self):
        if self.state in ["MENU", "CHARACTER_SELECT", "SETTINGS"]:
            self.play_music("menu_music.mp3")
        elif self.state == "GAME":
            self.play_music("MUSIC1.mp3")
            
    def main_loop(self):
        char1 = None
        char2 = None
        hp = 3
        rounds = 1
        selected_map = None

        while True:

            self.update_music()  

            if self.state == "MENU":
                self.state = self.menu.handle_events()
                if self.state == "PLAY":
                    self.state = "CHARACTER_SELECT"
                self.menu.draw(screen)

            elif self.state == "CHARACTER_SELECT":
                self.state = self.character_selection.handle_events()
                self.character_selection.draw(screen)

                if self.state == "SETTINGS":
                    char1 = self.character_selection.player1_selected
                    char2 = self.character_selection.player2_selected
                    self.settings = Settings(font)

            elif self.state == "SETTINGS":
                self.settings.draw(screen)
                self.state = self.settings.handle_events()  # Update state based on settings
                if self.state == "GAME":
                    rounds = self.settings.rounds
                    hp = self.settings.hp
                    selected_map = self.settings.selected_map
                    self.game = Game(font,char1,char2,hp,rounds,selected_map)


            elif self.state == "GAME":
                if self.game is None:
                    self.game = Game(font, char1, char2,hp,rounds,selected_map)
                self.state = self.game.handle_events()
                game_state = self.game.update()
                if game_state == "GAME_OVER":
                    self.state = "GAME_OVER"
                if game_state == "ROUND_OVER":
                    self.state = "ROUND_OVER"
                self.game.draw(screen)

            elif self.state == "ROUND_OVER":
                if self.game:
                    self.game.round_over(screen)
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        return
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_SPACE:  # Continue to the next round
                            self.game.reset_round()
                            self.state = "GAME"

            elif self.state == "GAME_OVER":
                if self.game:
                    self.game.game_over(screen)
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        return
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_r:
                            self.game = Game(font, char1, char2,hp,rounds,selected_map)
                            self.state = "GAME"
                        elif event.key == pygame.K_q:
                            self.state = "MENU"
                            self.game = None

            elif self.state == "QUIT":
                return

            clock.tick(FPS)
            pygame.display.flip()

if __name__ == "__main__":
    game_state = GameState()
    game_state.main_loop()
    pygame.quit()
    sys.exit()