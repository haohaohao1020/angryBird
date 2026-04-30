import random

class Background:
    """
    Background class for drawing the game background.
    """
    
    def __init__(self, screen_width, screen_height, ground_height):
        """
        Initialize the background.
        
        Args:
            screen_width (int): Screen width
            screen_height (int): Screen height
            ground_height (int): Height of the ground
        """
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.ground_height = ground_height
        self.ground_y = screen_height - ground_height
        
        self.sky_color = (135, 206, 235)
        self.ground_color = (34, 139, 34)
        self.ground_dark_color = (20, 100, 20)
        self.grass_color = (50, 180, 50)
        
        self.clouds = self._generate_clouds()
        self.hills = self._generate_hills()
        self.grass_blades = self._generate_grass()
    
    def _generate_clouds(self):
        """
        Generate cloud positions.
        
        Returns:
            list: List of cloud dictionaries
        """
        clouds = []
        for i in range(5):
            cloud = {
                'x': random.randint(0, self.screen_width + 400),
                'y': random.randint(50, 200),
                'size': random.randint(40, 80),
                'speed': random.uniform(0.1, 0.3)
            }
            clouds.append(cloud)
        return clouds
    
    def _generate_hills(self):
        """
        Generate hill positions.
        
        Returns:
            list: List of hill dictionaries
        """
        hills = []
        hill_colors = [
            (40, 120, 40),
            (35, 110, 35),
            (45, 130, 45)
        ]
        
        for i in range(4):
            hill = {
                'x': i * 400 - 100,
                'width': random.randint(300, 500),
                'height': random.randint(100, 180),
                'color': random.choice(hill_colors)
            }
            hills.append(hill)
        return hills
    
    def _generate_grass(self):
        """
        Generate grass blade positions.
        
        Returns:
            list: List of grass blade dictionaries
        """
        grass = []
        for i in range(100):
            blade = {
                'x': random.randint(0, self.screen_width),
                'height': random.randint(5, 15),
                'offset': random.uniform(-3, 3)
            }
            grass.append(blade)
        return grass
    
    def update(self):
        """
        Update background animations (clouds moving).
        """
        for cloud in self.clouds:
            cloud['x'] += cloud['speed']
            if cloud['x'] > self.screen_width + 200:
                cloud['x'] = -200
                cloud['y'] = random.randint(50, 200)
    
    def draw(self, surface, camera_offset=(0, 0)):
        """
        Draw the background on the surface.
        
        Args:
            surface: Pygame surface to draw on
            camera_offset: Camera offset (x, y)
        """
        import pygame
        
        surface.fill(self.sky_color)
        
        for hill in self.hills:
            hill_x = hill['x'] - camera_offset[0] * 0.3
            pygame.draw.ellipse(
                surface,
                hill['color'],
                (
                    hill_x,
                    self.ground_y - hill['height'],
                    hill['width'],
                    hill['height'] * 2
                )
            )
        
        for cloud in self.clouds:
            self._draw_cloud(surface, cloud, camera_offset)
        
        pygame.draw.rect(
            surface,
            self.ground_color,
            (0, self.ground_y, self.screen_width, self.ground_height)
        )
        
        pygame.draw.rect(
            surface,
            self.grass_color,
            (0, self.ground_y, self.screen_width, 10)
        )
        
        self._draw_grass(surface, camera_offset)
    
    def _draw_cloud(self, surface, cloud, camera_offset):
        """
        Draw a single cloud.
        
        Args:
            surface: Pygame surface to draw on
            cloud (dict): Cloud information
            camera_offset: Camera offset (x, y)
        """
        import pygame
        
        x = cloud['x'] - camera_offset[0] * 0.5
        y = cloud['y']
        size = cloud['size']
        
        pygame.draw.circle(surface, (255, 255, 255), (int(x), int(y)), int(size * 0.4))
        pygame.draw.circle(surface, (255, 255, 255), (int(x + size * 0.3), int(y - size * 0.1)), int(size * 0.35))
        pygame.draw.circle(surface, (255, 255, 255), (int(x + size * 0.6), int(y)), int(size * 0.3))
        pygame.draw.circle(surface, (255, 255, 255), (int(x + size * 0.3), int(y + size * 0.1)), int(size * 0.25))
    
    def _draw_grass(self, surface, camera_offset):
        """
        Draw grass blades.
        
        Args:
            surface: Pygame surface to draw on
            camera_offset: Camera offset (x, y)
        """
        import pygame
        
        grass_colors = [
            (60, 170, 60),
            (50, 160, 50),
            (70, 180, 70)
        ]
        
        for blade in self.grass_blades:
            x = blade['x'] - camera_offset[0]
            if 0 <= x <= self.screen_width:
                color = random.choice(grass_colors)
                pygame.draw.line(
                    surface,
                    color,
                    (x, self.ground_y),
                    (x + blade['offset'], self.ground_y - blade['height']),
                    2
                )
    
    def resize(self, screen_width, screen_height, ground_height):
        """
        Resize the background when screen size changes.
        
        Args:
            screen_width (int): New screen width
            screen_height (int): New screen height
            ground_height (int): New ground height
        """
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.ground_height = ground_height
        self.ground_y = screen_height - ground_height
        
        self.clouds = self._generate_clouds()
        self.hills = self._generate_hills()
        self.grass_blades = self._generate_grass()
