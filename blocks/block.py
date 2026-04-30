from enum import Enum

class BlockMaterial(Enum):
    WOOD = 0
    ICE = 1
    STONE = 2

BLOCK_MATERIAL_PROPERTIES = {
    BlockMaterial.WOOD: {
        'health': 50,
        'hardness': 1.0,
        'color': (139, 90, 43),
        'damage_color': (100, 60, 20),
        'name': 'Wood'
    },
    BlockMaterial.ICE: {
        'health': 30,
        'hardness': 0.5,
        'color': (173, 216, 230),
        'damage_color': (100, 150, 180),
        'name': 'Ice'
    },
    BlockMaterial.STONE: {
        'health': 100,
        'hardness': 2.0,
        'color': (128, 128, 128),
        'damage_color': (80, 80, 80),
        'name': 'Stone'
    }
}

class Block:
    """
    Block class representing an obstacle in the game.
    """
    
    def __init__(self, x, y, width, height, material=BlockMaterial.WOOD):
        """
        Initialize a block.
        
        Args:
            x (float): X position (left edge)
            y (float): Y position (top edge)
            width (float): Block width
            height (float): Block height
            material (BlockMaterial): Block material type
        """
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.material = material
        
        properties = BLOCK_MATERIAL_PROPERTIES[material]
        self.max_health = properties['health']
        self.health = properties['health']
        self.hardness = properties['hardness']
        self.color = properties['color']
        self.damage_color = properties['damage_color']
        self.name = properties['name']
        
        self.is_alive = True
        self.damage_level = 0
    
    def get_rect(self):
        """
        Get the rectangle bounds of the block.
        
        Returns:
            tuple: (x, y, width, height)
        """
        return (self.x, self.y, self.width, self.height)
    
    def get_center(self):
        """
        Get the center position of the block.
        
        Returns:
            tuple: (center_x, center_y)
        """
        return (self.x + self.width / 2, self.y + self.height / 2)
    
    def take_damage(self, damage, impact_velocity=0):
        """
        Apply damage to the block.
        
        Args:
            damage (float): Base damage amount
            impact_velocity (float): Velocity of the impacting object
        
        Returns:
            bool: True if block was destroyed, False otherwise
        """
        if not self.is_alive:
            return False
        
        velocity_factor = max(1.0, impact_velocity / 5.0)
        actual_damage = damage * velocity_factor / self.hardness
        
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
        Apply explosion damage to the block.
        
        Args:
            explosion_x (float): X position of explosion center
            explosion_y (float): Y position of explosion center
            explosion_radius (float): Radius of explosion
            damage (float): Base damage at explosion center
        
        Returns:
            bool: True if block was destroyed, False otherwise
        """
        import math
        
        if not self.is_alive:
            return False
        
        center_x, center_y = self.get_center()
        
        distance = math.sqrt(
            (center_x - explosion_x)**2 + 
            (center_y - explosion_y)**2
        )
        
        if distance > explosion_radius:
            return False
        
        distance_factor = 1 - (distance / explosion_radius)
        actual_damage = damage * distance_factor
        
        return self.take_damage(actual_damage)
    
    def reset(self):
        """
        Reset the block to initial state.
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
        Draw the block on the surface.
        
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
        
        pygame.draw.rect(
            surface,
            current_color,
            (screen_x, screen_y, self.width, self.height)
        )
        
        pygame.draw.rect(
            surface,
            (50, 50, 50),
            (screen_x, screen_y, self.width, self.height),
            2
        )
        
        if self.material == BlockMaterial.WOOD:
            line_color = (100, 70, 30)
            for i in range(1, 3):
                line_y = screen_y + int(self.height * i / 3)
                pygame.draw.line(
                    surface,
                    line_color,
                    (screen_x + 2, line_y),
                    (screen_x + self.width - 2, line_y),
                    1
                )
        
        elif self.material == BlockMaterial.ICE:
            shine_color = (255, 255, 255, 100)
            pygame.draw.line(
                surface,
                (200, 230, 255),
                (screen_x + 5, screen_y + 5),
                (screen_x + self.width - 10, screen_y + 5),
                2
            )
        
        elif self.material == BlockMaterial.STONE:
            crack_color = (80, 80, 80)
            if self.damage_level > 0.3:
                pygame.draw.line(
                    surface,
                    crack_color,
                    (screen_x + self.width // 3, screen_y),
                    (screen_x + self.width // 2, screen_y + self.height),
                    2
                )
            if self.damage_level > 0.6:
                pygame.draw.line(
                    surface,
                    crack_color,
                    (screen_x + self.width * 2 // 3, screen_y),
                    (screen_x + self.width // 2, screen_y + self.height),
                    2
                )
