
import pygame
from const import BUTTON_WIDTH, BUTTON_HEIGHT, BUTTON_ALPHA, HEIGHT, WIDTH, BLACK, WHITE, BUTTON_SMALL_WIDTH

class Button:
    def __init__(self, x, y, text, font, BUTTON_WIDTH=BUTTON_WIDTH, BUTTON_HEIGHT=BUTTON_HEIGHT):
        self.rect = pygame.Rect(x, y, BUTTON_WIDTH, BUTTON_HEIGHT)
        self.text = text
        self.surface = pygame.Surface((BUTTON_WIDTH, BUTTON_HEIGHT), pygame.SRCALPHA)
        self.surface.fill((255, 255, 255, BUTTON_ALPHA))  # Transparent fill
        self.font = font
        self.selected = False  # Indicates whether the button is selected

        

    def draw(self, screen):
        # Draw the button surface
        screen.blit(self.surface, self.rect)
        
        # Draw the outline (light gray if selected, white otherwise)
        outline_color = (192, 192, 192) if self.selected else WHITE
        pygame.draw.rect(screen, outline_color, self.rect, 2)
        
        # Render and draw the text
        text_surf = self.font.render(self.text, True, WHITE)
        text_rect = text_surf.get_rect(center=self.rect.center)
        screen.blit(text_surf, text_rect)


class Settings:
    def __init__(self, font):
        self.font = font
        self.hp = 3  # Default HP value
        self.rounds = 3  # Default Level value
        self.selected_map = 1  # Variable to store the selected map

        # Map and Continue Buttons
        self.buttons = [
            Button(WIDTH // 2 + 20, HEIGHT // 2 + 220, "Continue", font),
            Button(WIDTH // 2 - 220, HEIGHT // 2 + 220, "Back", font),
            Button(WIDTH // 2 - 210, HEIGHT // 2, "tower map", font),
            Button(WIDTH // 2 + 10, HEIGHT // 2, "line map", font),
            Button(WIDTH // 2 - 210, HEIGHT // 2 + 60, "platforms map", font),
            Button(WIDTH // 2 + 10, HEIGHT // 2 + 60, "bridge map", font),
            Button(WIDTH // 2 - 100, HEIGHT // 2 + 120, "grid map", font),
        ]

        self.hp_minus = Button(WIDTH // 2 - 100, HEIGHT // 2 - 200, "-", font, BUTTON_SMALL_WIDTH, BUTTON_HEIGHT)
        self.hp_plus = Button(WIDTH // 2 + 50, HEIGHT // 2 - 200, "+", font, BUTTON_SMALL_WIDTH, BUTTON_HEIGHT)

        self.rounds_minus = Button(WIDTH // 2 - 100, HEIGHT // 2 - 100, "-", font, BUTTON_SMALL_WIDTH, BUTTON_HEIGHT)
        self.rounds_plus = Button(WIDTH // 2 + 50, HEIGHT // 2 - 100, "+", font, BUTTON_SMALL_WIDTH, BUTTON_HEIGHT)

        # Load the background image
        try:
            self.background = pygame.image.load('Settings background.jpg')  # Replace with your image path
            self.background = pygame.transform.scale(self.background, (WIDTH, HEIGHT))  # Scale the image to fit the screen
        except pygame.error as e:
            print(f"Error loading background image: {e}")
            self.background = None  # Fallback to None if image loading fails

        # Control Texts for Players
        self.player_1_controls = [
            "Player 1 Controls:",
            "Move: AWSD",
            "Shoot: C",
            "Bomb: V",
            "Ability: B"
        ]

        self.player_2_controls = [
            "Player 2 Controls:",
            "Move: Arrows",
            "Shoot: /",
            "Bomb: .",
            "Ability: ,"
        ]


    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "QUIT"
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Left click
                    # HP adjustment
                    if self.hp_plus.rect.collidepoint(event.pos) and self.hp < 10:
                        self.hp += 1
                    if self.hp_minus.rect.collidepoint(event.pos) and self.hp > 0:
                        self.hp -= 1

                    # Level adjustment
                    if self.rounds_plus.rect.collidepoint(event.pos) and self.rounds < 5:
                        self.rounds += 1
                    if self.rounds_minus.rect.collidepoint(event.pos) and self.rounds > 0:
                        self.rounds -= 1

                    # Handle map and continue buttons
                    for idx, button in enumerate(self.buttons):
                        if button.rect.collidepoint(event.pos):
                            if button.text == "Continue":
                                return "GAME"
                            if button.text == "Back":
                                return "CHARACTER_SELECT"
                            elif "map" in button.text:
                                self.selected_map = idx - 1  # Save selected map (1 to 5)
                                print(f"Selected Map: {self.selected_map}")
                                
                                # Set selected state
                                for btn in self.buttons:
                                    btn.selected = False
                                button.selected = True
        return "SETTINGS"

    def draw(self, screen):
        # Draw the background image if loaded
        if self.background:
            screen.blit(self.background, (0, 0))  # Position it at the top-left corner
        else:
            screen.fill(BLACK)  # Fallback to black if image isn't loaded

        # Remove the labels for Health Points and Number of Rounds (just showing the values)
        # Render HP and Level values
        hp_value = self.font.render(f"{self.hp}", True, WHITE)
        screen.blit(hp_value, (WIDTH // 2, HEIGHT // 2 - 200))
        self.hp_minus.rect.topleft = (WIDTH // 2 - 100, HEIGHT // 2 - 200)
        self.hp_plus.rect.topleft = (WIDTH // 2 + 50, HEIGHT // 2 - 200)
        self.hp_minus.draw(screen)
        self.hp_plus.draw(screen)

        level_value = self.font.render(f"{self.rounds}", True, WHITE)
        screen.blit(level_value, (WIDTH // 2, HEIGHT // 2 - 100))  # Position Level number
        self.rounds_minus.rect.topleft = (WIDTH // 2 - 100, HEIGHT // 2 - 100)
        self.rounds_plus.rect.topleft = (WIDTH // 2 + 50, HEIGHT // 2 - 100)
        self.rounds_minus.draw(screen)
        self.rounds_plus.draw(screen)

        # Draw "+" and "-" buttons
        self.hp_plus.draw(screen)
        self.hp_minus.draw(screen)
        self.rounds_plus.draw(screen)
        self.rounds_minus.draw(screen)

        # Draw map and continue buttons
        for button in self.buttons:
            button.draw(screen)

        # Render and draw the control texts
        # Player 1 Controls (Left corner)
        player_1_texts = [self.font.render(line, True, WHITE) for line in self.player_1_controls]
        y_offset = 20
        for text in player_1_texts:
            screen.blit(text, (20, y_offset))
            y_offset += text.get_height() + 5  # Adjust spacing

        # Player 2 Controls (Right corner)
        player_2_texts = [self.font.render(line, True, WHITE) for line in self.player_2_controls]
        y_offset = 20
        for text in player_2_texts:
            screen.blit(text, (WIDTH - 220, y_offset))  # 220px from the right edge
            y_offset += text.get_height() + 5  # Adjust spacing

        pygame.display.flip()
