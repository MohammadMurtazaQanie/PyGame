# import pygame

# from const import BUTTON_WIDTH, BUTTON_HEIGHT, BUTTON_ALPHA, HEIGHT, WIDTH, BLACK, WHITE

# class Button:
#     def __init__(self, x, y, text, font):
#         self.rect = pygame.Rect(x, y, BUTTON_WIDTH, BUTTON_HEIGHT)
#         self.text = text
#         self.surface = pygame.Surface((BUTTON_WIDTH, BUTTON_HEIGHT), pygame.SRCALPHA)
#         self.surface.fill((255, 255, 255, BUTTON_ALPHA))  # Transparent fill
#         self.font = font

#     def draw(self, screen):
#         # Draw the button surface
#         screen.blit(self.surface, self.rect)
        
#         # Draw the white outline
#         pygame.draw.rect(screen, WHITE, self.rect, 2)
        
#         # Render and draw the text
#         text_surf = self.font.render(self.text, True, WHITE)
#         text_rect = text_surf.get_rect(center=self.rect.center)
#         screen.blit(text_surf, text_rect)

# class Menu:
#     def __init__(self, font):
#         self.buttons = [
#             Button(WIDTH // 2 - 100, HEIGHT // 2 - 60, "Play", font),
#             Button(WIDTH // 2 - 100, HEIGHT // 2, "Quit", font),
#         ]

#     def handle_events(self):
#         for event in pygame.event.get():
#             if event.type == pygame.QUIT:
#                 return "QUIT"
#             if event.type == pygame.MOUSEBUTTONDOWN:
#                 if event.button == 1:  # Left mouse button
#                     for button in self.buttons:
#                         if button.rect.collidepoint(event.pos):
#                             if button.text == "Play":
#                                 return "PLAY"
#                             elif button.text == "Quit":
#                                 return "QUIT"
#         return "MENU"

#     def draw(self, screen):
#         screen.fill(BLACK)
#         for button in self.buttons:
#             button.draw(screen)
#         pygame.display.flip()

























# import pygame
# from const import BUTTON_WIDTH, BUTTON_HEIGHT, BUTTON_ALPHA, HEIGHT, WIDTH, BLACK, WHITE

# class Button:
#     def __init__(self, x, y, text, font):
#         self.rect = pygame.Rect(x, y, BUTTON_WIDTH, BUTTON_HEIGHT)
#         self.text = text
#         self.surface = pygame.Surface((BUTTON_WIDTH, BUTTON_HEIGHT), pygame.SRCALPHA)
#         self.surface.fill((255, 255, 255, BUTTON_ALPHA))  # Transparent fill
#         self.font = font

#     def draw(self, screen):
#         # Draw the button surface
#         screen.blit(self.surface, self.rect)
        
#         # Draw the white outline
#         pygame.draw.rect(screen, WHITE, self.rect, 2)
        
#         # Render and draw the text
#         text_surf = self.font.render(self.text, True, WHITE)
#         text_rect = text_surf.get_rect(center=self.rect.center)
#         screen.blit(text_surf, text_rect)

# class Menu:
#     def __init__(self, font):
#         self.buttons = [
#             Button(WIDTH // 2 - 100, HEIGHT // 2 - 60, "Play", font),
#             Button(WIDTH // 2 - 100, HEIGHT // 2, "Quit", font),
#         ]
        
#         # Try to load the background image
#         try:
#             self.background = pygame.image.load('Desktop - 1.jpg')
#             self.background = pygame.transform.scale(self.background, (WIDTH, HEIGHT))  # Scale to fit screen
#         except pygame.error as e:
#             print(f"Error loading background image: {e}")
#             self.background = None  # Set to None if image loading fails

#     def handle_events(self):
#         for event in pygame.event.get():
#             if event.type == pygame.QUIT:
#                 return "QUIT"
#             if event.type == pygame.MOUSEBUTTONDOWN:
#                 if event.button == 1:  # Left mouse button
#                     for button in self.buttons:
#                         if button.rect.collidepoint(event.pos):
#                             if button.text == "Play":
#                                 return "PLAY"
#                             elif button.text == "Quit":
#                                 return "QUIT"
#         return "MENU"

#     def draw(self, screen):
#         # Draw the background image if loaded
#         if self.background:
#             screen.blit(self.background, (0, 0))  # Position it at the top-left corner
#         else:
#             # Fallback color if the image is not loaded
#             screen.fill(BLACK)
        
#         # Draw the buttons
#         for button in self.buttons:
#             button.draw(screen)
        
#         pygame.display.flip()















import pygame
from const import BUTTON_WIDTH, BUTTON_HEIGHT, BUTTON_ALPHA, HEIGHT, WIDTH, BLACK, WHITE

class Button:
    def __init__(self, x, y, text, font):
        self.rect = pygame.Rect(x, y, BUTTON_WIDTH, BUTTON_HEIGHT)
        self.text = text
        self.surface = pygame.Surface((BUTTON_WIDTH, BUTTON_HEIGHT), pygame.SRCALPHA)
        self.surface.fill((255, 255, 255, BUTTON_ALPHA))  # Transparent fill
        self.font = font

    def draw(self, screen):
        # Draw the button surface
        screen.blit(self.surface, self.rect)
        
        # Draw the white outline
        pygame.draw.rect(screen, WHITE, self.rect, 2)
        
        # Render and draw the text
        text_surf = self.font.render(self.text, True, WHITE)
        text_rect = text_surf.get_rect(center=self.rect.center)
        screen.blit(text_surf, text_rect)

class Menu:
    def __init__(self, font):
        button_gap = 20  # Gap between buttons (you can adjust this)
        
        # Place buttons side-by-side and lower on the screen
        self.buttons = [
            Button(WIDTH // 2 - BUTTON_WIDTH - button_gap // 2, HEIGHT // 2 + 100, "Play", font),  # Left button
            Button(WIDTH // 2 + button_gap // 2, HEIGHT // 2 + 100, "Quit", font),  # Right button
        ]
        
        # Try to load the background image
        try:
            self.background = pygame.image.load('Desktop - 1.jpg')
            self.background = pygame.transform.scale(self.background, (WIDTH, HEIGHT))  # Scale to fit screen
        except pygame.error as e:
            print(f"Error loading background image: {e}")
            self.background = None  # Set to None if image loading fails

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "QUIT"
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Left mouse button
                    for button in self.buttons:
                        if button.rect.collidepoint(event.pos):
                            if button.text == "Play":
                                return "PLAY"
                            elif button.text == "Quit":
                                return "QUIT"
        return "MENU"

    def draw(self, screen):
        # Draw the background image if loaded
        if self.background:
            screen.blit(self.background, (0, 0))  # Position it at the top-left corner
        else:
            # Fallback color if the image is not loaded
            screen.fill(BLACK)
        
        # Draw the buttons
        for button in self.buttons:
            button.draw(screen)
        
        pygame.display.flip()
