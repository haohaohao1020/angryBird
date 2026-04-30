from enum import Enum
import math
from .collision_detector import CollisionDetector
from .collision_algorithms import resolve_circle_rect_collision

class CollisionType(Enum):
    BIRD_PIG = 'bird_pig'
    BIRD_BLOCK = 'bird_block'
    BIRD_GROUND = 'bird_ground'
    PIG_BLOCK = 'pig_block'

class CollisionManager:
    """
    Manager class for handling all collision detection and response in the game.
    """
    
    def __init__(self, ground_y):
        """
        Initialize the collision manager.
        
        Args:
            ground_y (float): Y position of the ground
        """
        self.detector = CollisionDetector()
        self.ground_y = ground_y
        
        self.collision_events = []
        self.damage_multiplier = 20
    
    def update(self, bird_manager, block_manager, pig_manager):
        """
        Update collision detection and handle all collisions.
        
        Args:
            bird_manager: BirdManager instance
            block_manager: BlockManager instance
            pig_manager: PigManager instance
        
        Returns:
            dict: Summary of collision events
        """
        self.collision_events = []
        
        flying_birds = bird_manager.get_flying_birds()
        alive_blocks = block_manager.get_alive_blocks()
        alive_pigs = pig_manager.get_alive_pigs()
        
        birds_blocks_collisions = self.detector.check_all_birds_blocks(flying_birds, alive_blocks)
        for collision in birds_blocks_collisions:
            self._handle_bird_block_collision(collision)
        
        birds_pigs_collisions = self.detector.check_all_birds_pigs(flying_birds, alive_pigs)
        for collision in birds_pigs_collisions:
            self._handle_bird_pig_collision(collision)
        
        birds_ground_collisions = self.detector.check_all_birds_ground(flying_birds, self.ground_y)
        for collision in birds_ground_collisions:
            self._handle_bird_ground_collision(collision)
        
        for bird in flying_birds:
            if hasattr(bird, 'get_explosion_info'):
                explosion_info = bird.get_explosion_info()
                if explosion_info:
                    self._handle_explosion(explosion_info, block_manager, pig_manager)
        
        return self._get_collision_summary()
    
    def _handle_bird_block_collision(self, collision):
        """
        Handle a collision between a bird and a block.
        
        Args:
            collision (dict): Collision information
        """
        bird = collision['bird']
        block = collision['block']
        
        speed = math.sqrt(bird.vx**2 + bird.vy**2)
        
        damage = speed * self.damage_multiplier
        
        block.take_damage(damage, speed)
        
        bird.vx *= 0.3
        bird.vy *= 0.3
        
        new_x, new_y, px, py = resolve_circle_rect_collision(
            bird.x, bird.y, bird.radius,
            block.x, block.y, block.width, block.height
        )
        bird.x = new_x
        bird.y = new_y
        
        if abs(px) > abs(py):
            bird.vx = -bird.vx * 0.5
        else:
            bird.vy = -bird.vy * 0.5
        
        collision['damage_dealt'] = damage
        collision['block_destroyed'] = not block.is_alive
        
        self.collision_events.append(collision)
    
    def _handle_bird_pig_collision(self, collision):
        """
        Handle a collision between a bird and a pig.
        
        Args:
            collision (dict): Collision information
        """
        bird = collision['bird']
        pig = collision['pig']
        
        speed = math.sqrt(bird.vx**2 + bird.vy**2)
        
        damage = speed * self.damage_multiplier * 2
        
        pig.take_damage(damage, speed)
        
        bird.vx *= 0.5
        bird.vy *= 0.5
        
        collision['damage_dealt'] = damage
        collision['pig_killed'] = not pig.is_alive
        
        self.collision_events.append(collision)
    
    def _handle_bird_ground_collision(self, collision):
        """
        Handle a collision between a bird and the ground.
        
        Args:
            collision (dict): Collision information
        """
        bird = collision['bird']
        
        bird.y = self.ground_y - bird.radius
        
        bird.vy = -bird.vy * 0.3
        bird.vx *= 0.8
        
        speed = math.sqrt(bird.vx**2 + bird.vy**2)
        if speed < 1.0:
            bird.vx = 0
            bird.vy = 0
        
        collision['stopped'] = speed < 1.0
        
        self.collision_events.append(collision)
    
    def _handle_explosion(self, explosion_info, block_manager, pig_manager):
        """
        Handle an explosion from a black bird.
        
        Args:
            explosion_info (dict): Explosion information
            block_manager: BlockManager instance
            pig_manager: PigManager instance
        """
        x = explosion_info['x']
        y = explosion_info['y']
        radius = explosion_info['radius']
        damage = explosion_info['damage']
        
        blocks_destroyed = block_manager.apply_explosion(x, y, radius, damage)
        
        pigs_killed = pig_manager.apply_explosion(x, y, radius, damage)
        
        explosion_event = {
            'type': 'explosion',
            'x': x,
            'y': y,
            'radius': radius,
            'damage': damage,
            'blocks_destroyed': blocks_destroyed,
            'pigs_killed': pigs_killed
        }
        
        self.collision_events.append(explosion_event)
    
    def _get_collision_summary(self):
        """
        Get a summary of all collision events.
        
        Returns:
            dict: Summary dictionary
        """
        summary = {
            'total_collisions': len(self.collision_events),
            'bird_pig': len([e for e in self.collision_events if e.get('type') == 'bird_pig']),
            'bird_block': len([e for e in self.collision_events if e.get('type') == 'bird_block']),
            'bird_ground': len([e for e in self.collision_events if e.get('type') == 'bird_ground']),
            'explosions': len([e for e in self.collision_events if e.get('type') == 'explosion']),
            'pigs_killed': sum(1 for e in self.collision_events if e.get('type') == 'bird_pig' and e.get('pig_killed')),
            'blocks_destroyed': sum(1 for e in self.collision_events if e.get('type') == 'bird_block' and e.get('block_destroyed'))
        }
        
        return summary
    
    def get_collision_events(self):
        """
        Get all collision events from the last update.
        
        Returns:
            list: List of collision event dictionaries
        """
        return self.collision_events
    
    def set_ground_y(self, ground_y):
        """
        Set the ground Y position.
        
        Args:
            ground_y (float): New ground Y position
        """
        self.ground_y = ground_y
    
    def set_damage_multiplier(self, multiplier):
        """
        Set the damage multiplier.
        
        Args:
            multiplier (float): New damage multiplier
        """
        self.damage_multiplier = multiplier
    
    def check_point_collision_with_birds(self, point_x, point_y, birds):
        """
        Check if a point collides with any bird.
        
        Args:
            point_x (float): X position of the point
            point_y (float): Y position of the point
            birds (list): List of bird objects
        
        Returns:
            Bird: The bird that was clicked, or None
        """
        from .collision_algorithms import check_point_in_circle
        
        for bird in birds:
            if check_point_in_circle(point_x, point_y, bird.x, bird.y, bird.radius):
                return bird
        
        return None
