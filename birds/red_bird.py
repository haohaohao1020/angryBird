from .base_bird import Bird

class RedBird(Bird):
    """
    Red Bird - basic bird with no special skill.
    """
    
    def __init__(self, x, y, radius=15):
        """
        Initialize a Red Bird.
        
        Args:
            x (float): Initial X position
            y (float): Initial Y position
            radius (float): Bird radius
        """
        super().__init__(x, y, radius)
        self.color = (255, 50, 50)
        self.name = "Red Bird"
    
    def activate_skill(self):
        """
        Red Bird has no special skill.
        
        Returns:
            bool: Always returns False
        """
        return False
    
    def can_activate_skill(self):
        """
        Red Bird cannot activate any skill.
        
        Returns:
            bool: Always returns False
        """
        return False
    
    def draw(self, surface, camera_offset=(0, 0)):
        """
        Draw the Red Bird with additional details.
        
        Args:
            surface: Pygame surface to draw on
            camera_offset: Camera offset (x, y)
        """
        import pygame
        
        if self.state == self.state.DESTROYED:
            return
        
        screen_x = int(self.x - camera_offset[0])
        screen_y = int(self.y - camera_offset[1])
        
        pygame.draw.circle(
            surface,
            self.color,
            (screen_x, screen_y),
            self.radius
        )
        
        pygame.draw.circle(
            surface,
            (255, 100, 100),
            (screen_x - 3, screen_y - 3),
            int(self.radius * 0.3)
        )
        
        pygame.draw.circle(
            surface,
            (255, 255, 255),
            (screen_x - 5, screen_y - 5),
            5
        )
        pygame.draw.circle(
            surface,
            (0, 0, 0),
            (screen_x - 4, screen_y - 5),
            2
        )
        
        pygame.draw.polygon(
            surface,
            (255, 200, 0),
            [
                (screen_x + 5, screen_y - 2),
                (screen_x + 15, screen_y),
                (screen_x + 5, screen_y + 2)
            ]
        )
        
        pygame.draw.ellipse(
            surface,
            (255, 150, 150),
            (screen_x - 12, screen_y, 6, 4)
        )
