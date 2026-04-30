import math
from .base_bird import Bird

class YellowBird(Bird):
    """
    Yellow Bird - accelerates in the current direction when skill is activated.
    """
    
    def __init__(self, x, y, radius=14):
        """
        Initialize a Yellow Bird.
        
        Args:
            x (float): Initial X position
            y (float): Initial Y position
            radius (float): Bird radius
        """
        super().__init__(x, y, radius)
        self.color = (255, 200, 0)
        self.name = "Yellow Bird"
        self.boost_multiplier = 2.5
        self.is_boosting = False
        self.boost_timer = 0
        self.boost_duration = 30
    
    def activate_skill(self):
        """
        Accelerate in the current flight direction.
        
        Returns:
            bool: True if skill was activated, False if already used
        """
        if not self.can_activate_skill():
            return False
        
        super().activate_skill()
        
        current_speed = math.sqrt(self.vx**2 + self.vy**2)
        
        if current_speed > 0.1:
            new_speed = current_speed * self.boost_multiplier
            direction = math.atan2(self.vy, self.vx)
            
            self.vx = new_speed * math.cos(direction)
            self.vy = new_speed * math.sin(direction)
            
            self.is_boosting = True
            self.boost_timer = self.boost_duration
            
            self.gravity_enabled = False
        
        return True
    
    def update(self, physics_engine=None):
        """
        Update bird position and state, including boost effect.
        
        Args:
            physics_engine: Physics engine to use for calculations
        """
        if self.is_boosting and self.boost_timer > 0:
            self.boost_timer -= 1
            if self.boost_timer <= 0:
                self.is_boosting = False
                self.gravity_enabled = True
        
        super().update(physics_engine)
    
    def reset(self, x, y):
        """
        Reset the bird to initial position.
        
        Args:
            x (float): New X position
            y (float): New Y position
        """
        super().reset(x, y)
        self.is_boosting = False
        self.boost_timer = 0
        self.gravity_enabled = True
    
    def draw(self, surface, camera_offset=(0, 0)):
        """
        Draw the Yellow Bird with additional details and boost effect.
        
        Args:
            surface: Pygame surface to draw on
            camera_offset: Camera offset (x, y)
        """
        import pygame
        
        if self.state == self.state.DESTROYED:
            return
        
        screen_x = int(self.x - camera_offset[0])
        screen_y = int(self.y - camera_offset[1])
        
        if self.is_boosting:
            for i in range(3):
                offset_x = -int(self.vx * 0.3 * (i + 1))
                offset_y = -int(self.vy * 0.3 * (i + 1))
                alpha = 255 - (i * 80)
                trail_color = (255, 150, 0)
                
                pygame.draw.circle(
                    surface,
                    trail_color,
                    (screen_x + offset_x, screen_y + offset_y),
                    int(self.radius * (1 - i * 0.2))
                )
        
        pygame.draw.circle(
            surface,
            self.color,
            (screen_x, screen_y),
            self.radius
        )
        
        pygame.draw.polygon(
            surface,
            (200, 150, 0),
            [
                (screen_x - self.radius, screen_y),
                (screen_x - self.radius - 10, screen_y - 10),
                (screen_x - self.radius - 8, screen_y),
                (screen_x - self.radius - 10, screen_y + 10)
            ]
        )
        
        pygame.draw.circle(
            surface,
            (255, 255, 255),
            (screen_x - 5, screen_y - 4),
            5
        )
        pygame.draw.circle(
            surface,
            (0, 0, 0),
            (screen_x - 4, screen_y - 4),
            2
        )
        
        pygame.draw.polygon(
            surface,
            (255, 150, 0),
            [
                (screen_x + 5, screen_y - 2),
                (screen_x + 15, screen_y),
                (screen_x + 5, screen_y + 2)
            ]
        )
