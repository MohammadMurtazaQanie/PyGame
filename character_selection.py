import pygame
import sys
from const import RED, BLUE, WIDTH, HEIGHT  # Assuming these constants are defined in const.py

class CharacterSelection:
    def __init__(self, screen, font):
        self.screen = screen
        self.screen_width = WIDTH
        self.screen_height = HEIGHT
        pygame.display.set_caption('Character Selection')

        # Define colors
        self.WHITE = (255, 255, 255)
        self.BLACK = (0, 0, 0)

        # Load background images
        self.background_image_game = pygame.image.load('Desktop - 3.jpg')
        self.background_image_game = pygame.transform.scale(self.background_image_game,
                                                             (self.screen_width, self.screen_height))

        # Load font for the buttons
        self.font = font

        # Initialize players' selections
        self.player1_selected = None
        self.player2_selected = None

        # Initialize button cubes
        self.continue_button = None
        self.quit_button = None

        # Function to draw text
    def draw_text(self, text, x, y, font, color):
        """Renders and draws text on the self.screen at the specified location."""
        label = font.render(text, True, color)
        self.screen.blit(label, (x, y))

    # Function to create a button (used for Continue and Quit buttons)
    def create_button(self, text, x, y,width, height):
        """Draws a button with transparent fill and returns its rect."""
        # Create a surface for the button with transparency
        button_surface = pygame.Surface((width, height), pygame.SRCALPHA)
        BUTTON_ALPHA = 200  # Adjust transparency level as needed
        button_surface.fill((255, 255, 255, 0))
        
        # Blit the button surface onto the screen
        self.screen.blit(button_surface, (x, y))
        
        # Draw a white outline around the button
        pygame.draw.rect(self.screen, self.WHITE, (x, y, width, height), 2)
        
        # Render and center the text on the button
        text_surf = self.font.render(text, True, self.WHITE)
        text_rect = text_surf.get_rect(center=(x + width // 2, y + height // 2))
        self.screen.blit(text_surf, text_rect)
        
        # Return the button's rect for collision detection
        return pygame.Rect(x, y, width, height)

    # Draw the shape functions
    def draw_circle(self, x, y, size, color, selected=False):
        """Draws a circle with an optional WHITE outline if selected."""
        pygame.draw.circle(self.screen, color, (x, y), size // 2)
        if selected:
            pygame.draw.circle(self.screen, self.WHITE, (x, y), size // 2, 5)

    def draw_cube(self, x, y, size, color, selected=False):
        """Draws a cube with an optional WHITE outline if selected."""
        pygame.draw.rect(self.screen, color, (x - size // 2, y - size // 2, size, size))
        if selected:
            pygame.draw.rect(self.screen, self.WHITE, (x - size // 2, y - size // 2, size, size), 5)

    def draw_triangle(self, x, y, size, color, selected=False):
        """Draws a triangle with an optional WHITE outline if selected."""
        points = [(x, y - size // 2), (x - size // 2, y + size // 2), (x + size // 2, y + size // 2)]
        pygame.draw.polygon(self.screen, color, points)
        if selected:
            pygame.draw.polygon(self.screen, self.WHITE, points, 5)

    def draw_abilities_window(self,mouse_x, mouse_y, shape_type, abilities_text):
        abilities_text = f"{abilities_text}"  
        
        # Font for the abilities text
        font = pygame.font.SysFont(None, 20)
        
        # Calculate the size of the window based on the text
        text_width, text_height = font.size(abilities_text)
        
        # Add padding around the text
        window_padding = 20
        window_width = text_width + window_padding * 2
        window_height = text_height + window_padding * 2
        
        # Draw the window background (black)
        pygame.draw.rect(self.screen, (0, 0, 0), (mouse_x, mouse_y, window_width, window_height))  # Black background
        
        # Draw the window border (white)
        border_thickness = 3
        pygame.draw.rect(self.screen, (255, 255, 255), (mouse_x - border_thickness, mouse_y - border_thickness, window_width + border_thickness * 2, window_height + border_thickness * 2), border_thickness)
        
        # Draw the text inside the abilities window (white text)
        self.draw_text(abilities_text, mouse_x + window_padding, mouse_y + window_padding, font, (255, 255, 255))


    # Handle shape grid drawing
    def draw_shape_grid(self):
        """Draws two groups of shapes for player selection and shows abilities window on hover."""
        shape_size = 150  # Increased size of the shapes
        grid_spacing = 200  # Distance between shapes in the grid
        left_x = self.screen_width // 4 - 150
        right_x = 3 * self.screen_width // 4 - 100
        y_start = self.screen_height // 2 - shape_size + 100  # Starting Y position for the shapes (centered and moved slightly lower)

        # Player 1 (left side)
        circle_rect_1 = pygame.Rect(left_x - shape_size // 2, y_start - shape_size // 2, shape_size, shape_size)
        cube_rect_1 = pygame.Rect(left_x + grid_spacing - shape_size // 2, y_start - shape_size // 2, shape_size, shape_size)
        triangle_rect_1 = pygame.Rect(left_x + grid_spacing // 2 - shape_size // 2, y_start + grid_spacing - shape_size // 2, shape_size, shape_size)
        
        # Player 2 (right side)
        circle_rect_2 = pygame.Rect(right_x - shape_size // 2, y_start - shape_size // 2, shape_size, shape_size)
        cube_rect_2 = pygame.Rect(right_x + grid_spacing - shape_size // 2, y_start - shape_size // 2, shape_size, shape_size)
        triangle_rect_2 = pygame.Rect(right_x + grid_spacing // 2 - shape_size // 2, y_start + grid_spacing - shape_size // 2, shape_size, shape_size)

        # Draw the shapes
        self.draw_circle(left_x, y_start, shape_size, RED,self.player1_selected == 'circle')
        self.draw_cube(left_x + grid_spacing, y_start, shape_size, RED,self.player1_selected == 'cube')
        self.draw_triangle(left_x + grid_spacing // 2, y_start + grid_spacing, shape_size, RED, self.player1_selected == 'triangle')

        self.draw_circle(right_x, y_start, shape_size, BLUE,self.player2_selected == 'circle')
        self.draw_cube(right_x + grid_spacing, y_start, shape_size, BLUE,self.player2_selected == 'cube')
        self.draw_triangle(right_x + grid_spacing // 2, y_start + grid_spacing, shape_size, BLUE, self.player2_selected == 'triangle')


        # Get mouse position
        mouse_x, mouse_y = pygame.mouse.get_pos()

        # Check hover over shapes and draw abilities window accordingly
        if circle_rect_1.collidepoint(mouse_x, mouse_y):
            self.draw_abilities_window(mouse_x, mouse_y, "Circle", "Better aerodynamics, dashes, shoots quicker")
        elif cube_rect_1.collidepoint(mouse_x, mouse_y):
            self.draw_abilities_window(mouse_x, mouse_y, "cube", "Shoots big slow brother cube")
        elif triangle_rect_1.collidepoint(mouse_x, mouse_y):
            self.draw_abilities_window(mouse_x, mouse_y, "Triangle", "Spiky guy placing spiky spikes")

        if circle_rect_2.collidepoint(mouse_x, mouse_y):
            self.draw_abilities_window(mouse_x, mouse_y, "Circle", "Better aerodynamics, dashes, shoots quicker")
        elif cube_rect_2.collidepoint(mouse_x, mouse_y):
            self.draw_abilities_window(mouse_x, mouse_y, "cube", "Shoots big slow brother cube")
        elif triangle_rect_2.collidepoint(mouse_x, mouse_y):
            self.draw_abilities_window(mouse_x, mouse_y, "Triangle", "Spiky guy placing spiky spikes")

    # Handle player selections and deselections
    def handle_selection(self, mouse_x, mouse_y):
        

        # Left side (Player 1)
        left_x = self.screen_width // 4 - 150
        y_start = self.screen_height // 2 - 150 + 100  # Adjusted for new Y starting point (slightly lower)
        grid_spacing = 200
        # Check if Player 1 clicked on a shape
        if left_x - 75 < mouse_x < left_x + 75 and y_start - 75 < mouse_y < y_start + 75:
            if self.player1_selected == 'circle':
                self.player1_selected = None  # Deselect if already selected
            else:
                self.player1_selected = 'circle'
        elif left_x + grid_spacing - 75 < mouse_x < left_x + grid_spacing + 75 and y_start - 75 < mouse_y < y_start + 75:
            if self.player1_selected == 'cube':
                self.player1_selected = None  # Deselect if already selected
            else:
                self.player1_selected = 'cube'
        elif left_x + grid_spacing // 2 - 75 < mouse_x < left_x + grid_spacing // 2 + 75 and y_start + grid_spacing - 75 < mouse_y < y_start + grid_spacing + 75:
            if self.player1_selected == 'triangle':
                self.player1_selected = None  # Deselect if already selected
            else:
                self.player1_selected = 'triangle'

        # Right side (Player 2)
        right_x = 3 * self.screen_width // 4 - 100
        if right_x - 75 < mouse_x < right_x + 75 and y_start - 75 < mouse_y < y_start + 75:
            if self.player2_selected == 'circle':
               self.player2_selected = None  # Deselect if already selected
            else:
               self. player2_selected = 'circle'
        elif right_x + grid_spacing - 75 < mouse_x < right_x + grid_spacing + 75 and y_start - 75 < mouse_y < y_start + 75:
            if self.player2_selected == 'cube':
                self.player2_selected = None  # Deselect if already selected
            else:
                self.player2_selected = 'cube'
        elif right_x + grid_spacing // 2 - 75 < mouse_x < right_x + grid_spacing // 2 + 75 and y_start + grid_spacing - 75 < mouse_y < y_start + grid_spacing + 75:
            if self.player2_selected == 'triangle':
                self.player2_selected = None  # Deselect if already selected
            else:
                self.player2_selected = 'triangle'

        
    def draw_continue_quit_buttons(self):
        """Draw Continue and Quit buttons at the bottom of the self.screen."""
        button_width=300 
        button_height=100 
        button_spacing=50 

        continue_button_x = (self.screen_width//2)+button_spacing
        quit_button_x = (self.screen_width//2)-button_width-button_spacing
        button_y=self.screen_height-150 

        continue_button=self.create_button('Continue',continue_button_x ,button_y ,
                                            button_width ,button_height)
        quit_button=self.create_button('Back',quit_button_x ,button_y ,
                                    button_width ,button_height)
        return continue_button ,quit_button

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "QUIT"
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_x, mouse_y = pygame.mouse.get_pos()
                self.handle_selection(mouse_x, mouse_y)

                # Check Continue button click
                if self.continue_button and self.continue_button.collidepoint(mouse_x, mouse_y):
                    if self.player1_selected and self.player2_selected:
                        return "SETTINGS"

                # Check Quit button click
                if self.quit_button and self.quit_button.collidepoint(mouse_x, mouse_y):
                    return "MENU"

        return "CHARACTER_SELECT"

    def draw(self, screen):
        # Clear the screen
        screen.fill(self.BLACK)
        
        # Draw background image
        screen.blit(self.background_image_game, (0, 0))

        # Draw shapes for selection
        self.continue_button, self.quit_button = self.draw_continue_quit_buttons()

        # Draw shape grid for player selection
        self.draw_shape_grid()

        pygame.display.flip()
