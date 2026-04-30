from .pig import Pig

class PigManager:
    """
    Manager class for handling all pigs in the game.
    """
    
    def __init__(self):
        """
        Initialize the pig manager.
        """
        self.pigs = []
    
    def add_pig(self, x, y, radius=18, health=50):
        """
        Add a new pig to the manager.
        
        Args:
            x (float): X position
            y (float): Y position
            radius (float): Pig radius
            health (float): Pig health
        
        Returns:
            Pig: The created pig
        """
        pig = Pig(x, y, radius, health)
        self.pigs.append(pig)
        return pig
    
    def add_pigs_from_positions(self, positions, radius=18, health=50):
        """
        Add multiple pigs from a list of positions.
        
        Args:
            positions (list): List of (x, y) tuples
            radius (float): Pig radius for all pigs
            health (float): Pig health for all pigs
        
        Returns:
            list: List of created Pig objects
        """
        created_pigs = []
        for x, y in positions:
            pig = self.add_pig(x, y, radius, health)
            created_pigs.append(pig)
        return created_pigs
    
    def add_pigs_from_layout(self, layout):
        """
        Add multiple pigs from a layout definition.
        
        Args:
            layout (list): List of dictionaries containing pig definitions:
                          [{'x': 100, 'y': 200, 'radius': 18, 'health': 50}, ...]
        """
        for pig_def in layout:
            self.add_pig(
                pig_def['x'],
                pig_def['y'],
                pig_def.get('radius', 18),
                pig_def.get('health', 50)
            )
    
    def get_alive_pigs(self):
        """
        Get all alive pigs.
        
        Returns:
            list: List of alive Pig objects
        """
        return [pig for pig in self.pigs if pig.is_alive]
    
    def get_dead_pigs(self):
        """
        Get all dead pigs.
        
        Returns:
            list: List of dead Pig objects
        """
        return [pig for pig in self.pigs if not pig.is_alive]
    
    def all_pigs_dead(self):
        """
        Check if all pigs are dead.
        
        Returns:
            bool: True if all pigs are dead (level complete condition)
        """
        return all(not pig.is_alive for pig in self.pigs)
    
    def update(self):
        """
        Update all pigs.
        """
        pass
    
    def draw(self, surface, camera_offset=(0, 0)):
        """
        Draw all alive pigs.
        
        Args:
            surface: Pygame surface to draw on
            camera_offset: Camera offset (x, y)
        """
        for pig in self.pigs:
            if pig.is_alive:
                pig.draw(surface, camera_offset)
    
    def reset(self):
        """
        Reset all pigs to initial state.
        """
        for pig in self.pigs:
            pig.reset()
    
    def clear(self):
        """
        Remove all pigs.
        """
        self.pigs = []
    
    def get_pigs_count(self):
        """
        Get the count of alive and total pigs.
        
        Returns:
            dict: Dictionary with 'alive' and 'total' counts
        """
        return {
            'alive': len(self.get_alive_pigs()),
            'total': len(self.pigs)
        }
    
    def apply_explosion(self, explosion_x, explosion_y, explosion_radius, damage):
        """
        Apply explosion damage to all pigs in range.
        
        Args:
            explosion_x (float): X position of explosion center
            explosion_y (float): Y position of explosion center
            explosion_radius (float): Radius of explosion
            damage (float): Base damage at explosion center
        
        Returns:
            int: Number of pigs killed by the explosion
        """
        killed_count = 0
        
        for pig in self.get_alive_pigs():
            if pig.take_explosion_damage(explosion_x, explosion_y, explosion_radius, damage):
                killed_count += 1
        
        return killed_count
