import math
from .base_bird import Bird

class BlackBird(Bird):
    """
    Black Bird - explodes when skill is activated, causing area damage.
    """
    
    def __init__(self, x, y, radius=18):
        """
        Initialize a Black Bird.
        
        Args:
            x (float): Initial X position
            y (float): Initial Y position
            radius (float): Bird radius
        """
        super().__init__(x, y, radius)
        self.color = (30, 30, 30)
        self.name = "Black Bird"
        self.explosion_radius = 80
        self.explosion_damage = 100
        self.is_exploding = False
        self.explosion_timer = 0
        self.explosion_duration = 20
    
    def activate_skill(self):
        """
        Explode, causing area damage.
        
        Returns:
            bool: True if skill was activated, False if already used
        """
        if not self.can_activate_skill():
            return False
        
        super().activate_skill()
        
        self.is_exploding = True
        self.explosion_timer = self.explosion_duration
        
        self.vx = 0
        self.vy = 0
        
        return True
    
    def update(self, physics_engine=None):
        """
        Update bird position and state, including explosion effect.
        
        Args:
            physics_engine: Physics engine to use for calculations
        """
        if self.is_exploding:
            self.explosion_timer -= 1
            if self.explosion_timer <= 0:
                self.is_exploding = False
                self.state = self.state.DESTROYED
            return
        
        if self.state != self.state.DESTROYED:
            super().update(physics_engine)
    
    def get_explosion_info(self):
        """
        Get information about the explosion.
        
        Returns:
            dict: Dictionary containing 'x', 'y', 'radius', 'damage'
                  or None if not exploding
        """
        if self.is_exploding and self.explosion_timer == self.explosion_duration - 1:
            return {
                'x': self.x,
                'y': self.y,
                'radius': self.explosion_radius,
                'damage': self.explosion_damage
            }
        return None
    
    def reset(self, x, y):
        """
        Reset the bird to initial position.
        
        Args:
            x (float): New X position
            y (float): New Y position
        """
        super().reset(x, y)
        self.is_exploding = False
        self.explosion_timer = 0
    
    def draw(self, surface, camera_offset=(0, 0)):
        """
        Draw the Black Bird with additional details and explosion effect.
        
        Args:
            surface: Pygame surface to draw on
            camera_offset: Camera offset (x, y)
        """
        import pygame
        
        if self.state == self.state.DESTROYED and not self.is_exploding:
            return
        
        screen_x = int(self.x - camera_offset[0])
        screen_y = int(self.y - camera_offset[1])
        
        if self.is_exploding:
            progress = 1 - (self.explosion_timer / self.explosion_duration)
            current_radius = int(self.explosion_radius * progress)
            alpha = int(255 * (1 - progress))
            
            explosion_colors = [
                (255, 100, 0),
                (255, 200, 0),
                (255, 50, 0),
                (255, 255, 200)
            ]
            
            for i, color in enumerate(explosion_colors):
                radius = int(current_radius * (1 - i * 0.2))
                if radius > 0:
                    pygame.draw.circle(
                        surface,
                        color,
                        (screen_x, screen_y),
                        radius
                    )
            
            return
        
        pygame.draw.circle(
            surface,
            self.color,
            (screen_x, screen_y),
            self.radius
        )
        
        pygame.draw.circle(
            surface,
            (80, 80, 80),
            (screen_x - 4, screen_y - 4),
            int(self.radius * 0.4)
        )
        
        pygame.draw.circle(
            surface,
            (255, 255, 255),
            (screen_x - 6, screen_y - 5),
            5
        )
        pygame.draw.circle(
            surface,
            (0, 0, 0),
            (screen_x - 5, screen_y - 5),
            2
        )
        
        pygame.draw.polygon(
            surface,
            (255, 150, 0),
            [
                (screen_x + 5, screen_y - 2),
                (screen_x + 14, screen_y),
                (screen_x + 5, screen_y + 2)
            ]
        )
        
        pygame.draw.circle(
            surface,
            (200, 200, 200),
            (screen_x, screen_y + 10),
            4
        )
