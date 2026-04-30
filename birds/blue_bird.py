import math
from .base_bird import Bird

class BlueBird(Bird):
    """
    Blue Bird - splits into 3 smaller birds when skill is activated.
    """
    
    def __init__(self, x, y, radius=12):
        """
        Initialize a Blue Bird.
        
        Args:
            x (float): Initial X position
            y (float): Initial Y position
            radius (float): Bird radius
        """
        super().__init__(x, y, radius)
        self.color = (50, 150, 255)
        self.name = "Blue Bird"
        self.split_birds = []
        self.is_original = True
    
    def activate_skill(self):
        """
        Split into 3 smaller birds.
        
        Returns:
            bool: True if skill was activated, False if already used
        """
        if not self.can_activate_skill() or not self.is_original:
            return False
        
        super().activate_skill()
        
        split_birds = []
        angles = [-0.3, 0, 0.3]
        
        current_speed = math.sqrt(self.vx**2 + self.vy**2)
        base_angle = math.atan2(self.vy, self.vx)
        
        for i, angle_offset in enumerate(angles):
            split_bird = BlueBird(self.x, self.y, radius=int(self.radius * 0.7))
            split_bird.is_original = False
            split_bird.state = self.state.FLYING
            split_bird.has_skill_used = True
            
            new_angle = base_angle + angle_offset
            new_speed = current_speed * 1.2
            
            split_bird.vx = new_speed * math.cos(new_angle)
            split_bird.vy = new_speed * math.sin(new_angle)
            split_bird.rotation = new_angle
            
            split_birds.append(split_bird)
        
        self.split_birds = split_birds
        
        return True
    
    def get_split_birds(self):
        """
        Get the split birds created by skill activation.
        
        Returns:
            list: List of BlueBird objects
        """
        return self.split_birds
    
    def clear_split_birds(self):
        """
        Clear the split birds list.
        """
        self.split_birds = []
    
    def reset(self, x, y):
        """
        Reset the bird to initial position.
        
        Args:
            x (float): New X position
            y (float): New Y position
        """
        super().reset(x, y)
        self.is_original = True
        self.split_birds = []
    
    def draw(self, surface, camera_offset=(0, 0)):
        """
        Draw the Blue Bird with additional details.
        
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
        
        pygame.draw.polygon(
            surface,
            (30, 120, 200),
            [
                (screen_x - self.radius, screen_y),
                (screen_x - self.radius - 8, screen_y - 8),
                (screen_x - self.radius - 5, screen_y)
            ]
        )
        
        pygame.draw.circle(
            surface,
            (255, 255, 255),
            (screen_x - 4, screen_y - 4),
            5
        )
        pygame.draw.circle(
            surface,
            (0, 0, 0),
            (screen_x - 3, screen_y - 4),
            2
        )
        
        pygame.draw.polygon(
            surface,
            (255, 200, 0),
            [
                (screen_x + 5, screen_y - 1),
                (screen_x + 12, screen_y),
                (screen_x + 5, screen_y + 1)
            ]
        )
