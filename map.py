import pygame

class Map:
    def __init__(self, width, height, platforms, spikes, background_image_path, background_color=(10, 10, 10), platform_color=(190, 190, 190)):
        self.width = width
        self.height = height
        self.background_color = background_color
        self.platform_color = platform_color
        self.platforms = self.initialize_platforms(platforms)
        self.spikes = self.initialize_spikes(spikes)

        self.background_image = None

        if background_image_path:
            self.background_image = pygame.image.load(background_image_path)
            self.background_image = pygame.transform.scale(self.background_image, (self.width, self.height))

    def initialize_platforms(self, platforms_data):
        return [pygame.Rect(x, y, width, height) for x, y, width, height in platforms_data]

    def initialize_spikes(self, spikes_data):
        return [pygame.Rect(x, y, width, height) for x, y, width, height in spikes_data]

    def draw(self, screen):
        if self.background_image:
            screen.blit(self.background_image, (0, 0))
        else:
            screen.fill(self.background_color)

        for platform in self.platforms:
            pygame.draw.rect(screen, self.platform_color, platform)
        for spike in self.spikes:
            pygame.draw.polygon(screen, self.platform_color, [
                (spike.left, spike.bottom),
                (spike.centerx, spike.top),
                (spike.right, spike.bottom)
            ])

    def get_platforms(self):
        return self.platforms

    def get_spikes(self):
        return self.spikes

def create_level_tower(width, height):
    print(width, height)
    platforms_data = [
        (0, height - 10, width, 10),
        (100, 750, 80, 10),
        (150, 650, 80, 10),
        (100, 550, 80, 10),
        (150, 450, 80, 10),
        (100, 350, 80, 10),
        (150, 250, 80, 10),
        (100, 150, 80, 10),
        (150, 50, 80, 10),
        
        ((width - 80)- 100, 750, 80, 10),
        ((width - 80)- 150, 650, 80, 10),
        ((width - 80) - 100, 550, 80, 10),
        ((width - 80) - 150, 450, 80, 10),
        ((width - 80) - 100, 350, 80, 10),
        ((width - 80)- 150, 250, 80, 10),
        ((width - 80) - 100, 150, 80, 10),
        ((width - 80) - 150, 50, 80, 10),
        

        # (650, 550, 80, 10),
        # (600, 450, 80, 10),
        # (650, 350, 80, 10),
        # (600, 250, 80, 10),
        # (650, 150, 80, 10),
        # (600, 50, 80, 10),
    ]

    spikes_data = []

    for i in range(4,9):
        spikes_data.append(((i-2)*150, height - 40, 30, 30) )
    
    return Map(
        width, 
        height, 
        platforms_data, 
        spikes=spikes_data,
        background_image_path="Map2.jpg",
    )

def create_level_2(width, height):
    platform_width = width  
    platform_height = 20  
    platform_x = 0  
    platform_y = height // 2  

    platforms_data = [
        (platform_x, platform_y, platform_width, platform_height)  
    ]


    spike_width = 30  
    spike_height = 30  
    spikes_data = [
        (x, height - spike_height, spike_width, spike_height)  
        for x in range(0, width, spike_width)  
    ]

    return Map(
        width,
        height,
        platforms=platforms_data,
        spikes=spikes_data,
        background_image_path="Map1.png",
    )

def create_level_3(width, height):
    platforms_data = [
        (0, height - 30, width, 30),  # Ground
        (50, 500, 100, 15),
        (250, 400, 150, 15),
        (500, 350, 200, 15),
        (750, 300, 100, 15),
        (600, 200, 150, 15),
        (300, 150, 100, 15),
        (100, 100, 80, 15),
    ]
    return Map(
        width, height, platforms_data,    
    )

def create_level_4(width, height):
    platforms_data = [
        (50, height // 2 - 10, 100, 20),  
        (width - 150, height // 2 - 10, 100, 20),  

        (200, height // 2 + 50, 120, 20),  
        (width - 320, height // 2 + 50, 120, 20),  

        (125, height // 2 + 20, 100, 20),  
        (width - 225, height // 2 + 20, 100, 20), 
        (width // 2 - 150, height // 2 + 100, 300, 20),
    ]

    spikes_data = [
        (x, height - 20, 30, 20) for x in range(0, width, 30)
    ]

    return Map(width, height, platforms_data, spikes_data, background_image_path="Map5.png")
def create_level_grid(width, height):
    platforms_data = [
        (0, height - 20, width, 20),  # Ground
        (100, height // 2 + 20, 100, 8), #p1 spawn
        (width-200, height // 2 + 20,100, 8), #p2 spawn
        
        # other
        (250, 100, 100, 8),
        (200, 200, 100, 8),
        (250, 300, 100, 8),
        (280, 400, 100, 8),
        (220, 500, 100, 8),
        (250, 600, 100, 8),
        (200, 700, 100, 8),

        (450 + 25, 100, 100, 8),
        (400 + 25, 200, 100, 8),
        (450 + 25, 300, 100, 8),
        (480 + 25, 400, 100, 8),
        (420 + 25, 500, 100, 8),
        (450 + 25, 600, 100, 8),
        (400 + 25, 700, 100, 8),

        (650+ 25, 100, 100, 8),
        (600+ 25, 200, 100, 8),
        (650+ 25, 300, 100, 8),
        (680+ 25, 400, 100, 8),
        (620+ 25, 500, 100, 8),
        (650+ 25, 600, 100, 8),
        (600+ 25, 700, 100, 8),

        (850 + 25+ 25, 100, 100, 8),
        (800 + 25+ 25, 200, 100, 8),
        (850 + 25+ 25, 300, 100, 8),
        (880 + 25+ 25, 400, 100, 8),
        (820 + 25+ 25, 500, 100, 8),
        (850 + 25+ 25, 600, 100, 8),
        (800 + 25 + 25, 700, 100, 8),
        
    ]

    spikes_data = []

    for i in range(0,20):
        spikes_data.append(((i)*100, height - 40, 30, 30) )

    return Map(
        width, height, platforms_data, spikes_data, background_image_path="Map3.png",
    )

def create_level_3(width, height):
    platforms = [
        pygame.Rect(50, height - 100, 150, 20),     # Starting platform
        pygame.Rect(250, height - 200, 150, 20),   # Higher platform
        pygame.Rect(450, height - 300, 150, 20),   # Next jump
        pygame.Rect(650, height - 250, 150, 20),   # Platform with spikes below
        pygame.Rect(850, height - 350, 150, 20),   # Narrow jump
        pygame.Rect(1050, height - 300, 150, 20),  # Final platform
    ]
    spikes = []
    spike_width = 50
    for x in range(0, width, spike_width):  # Fill the ground with spikes
        spikes.append(pygame.Rect(x, height - 25, spike_width, 25))
    return Map(
        width, height, platforms, spikes, background_image_path="Map3.png")

