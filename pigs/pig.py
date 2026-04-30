import math

class Pig:
    """
    Pig class representing the enemy in the game.
    """
    
    def __init__(self, x, y, radius=18, health=50):
        """
        Initialize a pig.
        
        Args:
            x (float): X position (center)
            y (float): Y position (center)
            radius (float): Pig radius
            health (float): Pig health
        """
        self.x = x
        self.y = y
        self.radius = radius
        self.max_health = health
        self.health = health
        
        self.is_alive = True
        self.color = (0, 150, 0)
        self.damage_color = (100, 100, 50)
        self.damage_level = 0
        
        self.eye_offset = 5
        self.eye_radius = 4
    
    def get_position(self):
        """
        Get the pig's position.
        
        Returns:
            tuple: (x, y) center position
        """
        return (self.x, self.y)
    
    def get_radius(self):
        """
        Get the pig's radius.
        
        Returns:
            float: Radius
        """
        return self.radius
    
    def take_damage(self, damage, impact_velocity=0):
        """
        Apply damage to the pig.
        
        Args:
            damage (float): Base damage amount
            impact_velocity (float): Velocity of the impacting object
        
        Returns:
            bool: True if pig was killed, False otherwise
        """
        if not self.is_alive:
            return False
        
        velocity_factor = max(1.0, impact_velocity / 3.0)
        actual_damage = damage * velocity_factor
        
        self.health -= actual_damage
        
        self.damage_level = 1 - (self.health / self.max_health)
        self.damage_level = max(0.0, min(1.0, self.damage_level))
        
        if self.health <= 0:
            self.is_alive = False
            self.health = 0
            return True
        
        return False
    
    def take_explosion_damage(self, explosion_x, explosion_y, explosion_radius, damage):
        """
        Apply explosion damage to the pig.
        
        Args:
            explosion_x (float): X position of explosion center
            explosion_y (float): Y position of explosion center
            explosion_radius (float): Radius of explosion
            damage (float): Base damage at explosion center
        
        Returns:
            bool: True if pig was killed, False otherwise
        """
        if not self.is_alive:
            return False
        
        distance = math.sqrt(
            (self.x - explosion_x)**2 + 
            (self.y - explosion_y)**2
        )
        
        if distance > explosion_radius:
            return False
        
        distance_factor = 1 - (distance / explosion_radius)
        actual_damage = damage * distance_factor
        
        return self.take_damage(actual_damage)
    
    def kill(self):
        """
        Immediately kill the pig.
        """
        self.is_alive = False
        self.health = 0
        self.damage_level = 1.0
    
    def reset(self):
        """
        Reset the pig to initial state.
        """
        self.health = self.max_health
        self.is_alive = True
        self.damage_level = 0
    
    def get_current_color(self):
        """
        Get the current color based on damage level.
        
        Returns:
            tuple: (r, g, b) color
        """
        if self.damage_level <= 0:
            return self.color
        
        r = int(self.color[0] + (self.damage_color[0] - self.color[0]) * self.damage_level)
        g = int(self.color[1] + (self.damage_color[1] - self.color[1]) * self.damage_level)
        b = int(self.color[2] + (self.damage_color[2] - self.color[2]) * self.damage_level)
        
        return (r, g, b)
    
    def draw(self, surface, camera_offset=(0, 0)):
        """
        Draw the pig on the surface.
        
        Args:
            surface: Pygame surface to draw on
            camera_offset: Camera offset (x, y)
        """
        import pygame
        
        if not self.is_alive:
            return
        
        screen_x = int(self.x - camera_offset[0])
        screen_y = int(self.y - camera_offset[1])
        
        current_color = self.get_current_color()
        
        pygame.draw.circle(
            surface,
            current_color,
            (screen_x, screen_y),
            self.radius
        )
        
        pygame.draw.ellipse(
            surface,
            (200, 150, 150),
            (screen_x - 8, screen_y + 2, 16, 10)
        )
        
        pygame.draw.circle(
            surface,
            (180, 100, 100),
            (screen_x - 4, screen_y + 5),
            2
        )
        pygame.draw.circle(
            surface,
            (180, 100, 100),
            (screen_x + 4, screen_y + 5),
            2
        )
        
        pygame.draw.circle(
            surface,
            (255, 255, 255),
            (screen_x - self.eye_offset, screen_y - self.eye_offset),
            self.eye_radius
        )
        pygame.draw.circle(
            surface,
            (255, 255, 255),
            (screen_x + self.eye_offset, screen_y - self.eye_offset),
            self.eye_radius
        )
        
        pygame.draw.circle(
            surface,
            (0, 0, 0),
            (screen_x - self.eye_offset + 1, screen_y - self.eye_offset),
            2
        )
        pygame.draw.circle(
            surface,
            (0, 0, 0),
            (screen_x + self.eye_offset + 1, screen_y - self.eye_offset),
            2
        )
        
        pygame.draw.ellipse(
            surface,
            (255, 200, 200),
            (screen_x - self.radius - 3, screen_y - 3, 8, 6)
        )
        pygame.draw.ellipse(
            surface,
            (255, 200, 200),
            (screen_x + self.radius - 5, screen_y - 3, 8, 6)
        )
        
        pygame.draw.line(
            surface,
            (100, 50, 50),
            (screen_x - 4, screen_y + 10),
            (screen_x + 4, screen_y + 10),
            2
        )
        
        if self.damage_level > 0.3:
            pygame.draw.line(
                surface,
                (80, 50, 50),
                (screen_x - 10, screen_y - 8),
                (screen_x - 5, screen_y - 5),
                2
            )
            pygame.draw.line(
                surface,
                (80, 50, 50),
                (screen_x - 5, screen_y - 8),
                (screen_x - 8, screen_y - 5),
                2
            )
