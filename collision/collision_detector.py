from .collision_algorithms import (
    check_circle_circle_collision,
    check_circle_rect_collision,
    check_circle_ground_collision
)

class CollisionDetector:
    """
    Detector class for checking collisions between game objects.
    """
    
    def __init__(self):
        """
        Initialize the collision detector.
        """
        self.collision_events = []
    
    def check_bird_pig_collision(self, bird, pig):
        """
        Check for collision between a bird and a pig.
        
        Args:
            bird: Bird object with x, y, radius attributes
            pig: Pig object with x, y, radius attributes
        
        Returns:
            dict: Collision info or None if no collision
        """
        if not bird or not pig:
            return None
        
        collision, distance, overlap = check_circle_circle_collision(
            bird.x, bird.y, bird.radius,
            pig.x, pig.y, pig.radius
        )
        
        if collision:
            return {
                'type': 'bird_pig',
                'bird': bird,
                'pig': pig,
                'distance': distance,
                'overlap': overlap
            }
        
        return None
    
    def check_bird_block_collision(self, bird, block):
        """
        Check for collision between a bird and a block.
        
        Args:
            bird: Bird object with x, y, radius attributes
            block: Block object with x, y, width, height attributes
        
        Returns:
            dict: Collision info or None if no collision
        """
        if not bird or not block:
            return None
        
        collision, closest_x, closest_y, distance = check_circle_rect_collision(
            bird.x, bird.y, bird.radius,
            block.x, block.y, block.width, block.height
        )
        
        if collision:
            return {
                'type': 'bird_block',
                'bird': bird,
                'block': block,
                'closest_x': closest_x,
                'closest_y': closest_y,
                'distance': distance
            }
        
        return None
    
    def check_bird_ground_collision(self, bird, ground_y):
        """
        Check for collision between a bird and the ground.
        
        Args:
            bird: Bird object with x, y, radius attributes
            ground_y (float): Y position of the ground
        
        Returns:
            dict: Collision info or None if no collision
        """
        if not bird:
            return None
        
        collision, overlap = check_circle_ground_collision(
            bird.y, bird.radius, ground_y
        )
        
        if collision:
            return {
                'type': 'bird_ground',
                'bird': bird,
                'overlap': overlap
            }
        
        return None
    
    def check_pig_block_collision(self, pig, block):
        """
        Check for collision between a pig and a block.
        
        Args:
            pig: Pig object with x, y, radius attributes
            block: Block object with x, y, width, height attributes
        
        Returns:
            dict: Collision info or None if no collision
        """
        if not pig or not block:
            return None
        
        collision, closest_x, closest_y, distance = check_circle_rect_collision(
            pig.x, pig.y, pig.radius,
            block.x, block.y, block.width, block.height
        )
        
        if collision:
            return {
                'type': 'pig_block',
                'pig': pig,
                'block': block,
                'closest_x': closest_x,
                'closest_y': closest_y,
                'distance': distance
            }
        
        return None
    
    def check_all_birds_pigs(self, birds, pigs):
        """
        Check collisions between all birds and all pigs.
        
        Args:
            birds (list): List of bird objects
            pigs (list): List of pig objects
        
        Returns:
            list: List of collision info dictionaries
        """
        collisions = []
        
        for bird in birds:
            for pig in pigs:
                collision = self.check_bird_pig_collision(bird, pig)
                if collision:
                    collisions.append(collision)
        
        return collisions
    
    def check_all_birds_blocks(self, birds, blocks):
        """
        Check collisions between all birds and all blocks.
        
        Args:
            birds (list): List of bird objects
            blocks (list): List of block objects
        
        Returns:
            list: List of collision info dictionaries
        """
        collisions = []
        
        for bird in birds:
            for block in blocks:
                collision = self.check_bird_block_collision(bird, block)
                if collision:
                    collisions.append(collision)
        
        return collisions
    
    def check_all_birds_ground(self, birds, ground_y):
        """
        Check collisions between all birds and the ground.
        
        Args:
            birds (list): List of bird objects
            ground_y (float): Y position of the ground
        
        Returns:
            list: List of collision info dictionaries
        """
        collisions = []
        
        for bird in birds:
            collision = self.check_bird_ground_collision(bird, ground_y)
            if collision:
                collisions.append(collision)
        
        return collisions
    
    def clear_collisions(self):
        """
        Clear the collision events list.
        """
        self.collision_events = []
    
    def add_collision(self, collision_info):
        """
        Add a collision event to the list.
        
        Args:
            collision_info (dict): Collision information
        """
        self.collision_events.append(collision_info)
    
    def get_collisions_by_type(self, collision_type):
        """
        Get all collisions of a specific type.
        
        Args:
            collision_type (str): Type of collision ('bird_pig', 'bird_block', etc.)
        
        Returns:
            list: List of collision info dictionaries
        """
        return [c for c in self.collision_events if c.get('type') == collision_type]
