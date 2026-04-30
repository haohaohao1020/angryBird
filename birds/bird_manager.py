from .base_bird import BirdState
from .red_bird import RedBird
from .blue_bird import BlueBird
from .yellow_bird import YellowBird
from .black_bird import BlackBird

class BirdManager:
    """
    Manager class for handling all birds in the game.
    """
    
    BIRD_TYPES = {
        'red': RedBird,
        'blue': BlueBird,
        'yellow': YellowBird,
        'black': BlackBird
    }
    
    def __init__(self, spawn_x, spawn_y):
        """
        Initialize the bird manager.
        
        Args:
            spawn_x (float): Default spawn X position
            spawn_y (float): Default spawn Y position
        """
        self.spawn_x = spawn_x
        self.spawn_y = spawn_y
        
        self.birds = []
        self.current_bird = None
        self.bird_queue = []
        self.launched_birds = []
        
        self.all_active_birds = []
    
    def create_bird(self, bird_type, x=None, y=None):
        """
        Create a new bird of the specified type.
        
        Args:
            bird_type (str): Type of bird ('red', 'blue', 'yellow', 'black')
            x (float): X position (defaults to spawn_x)
            y (float): Y position (defaults to spawn_y)
        
        Returns:
            Bird: The created bird object
        """
        if bird_type not in self.BIRD_TYPES:
            raise ValueError(f"Unknown bird type: {bird_type}")
        
        bird_x = x if x is not None else self.spawn_x
        bird_y = y if y is not None else self.spawn_y
        
        bird_class = self.BIRD_TYPES[bird_type]
        bird = bird_class(bird_x, bird_y)
        
        return bird
    
    def add_bird_to_queue(self, bird_type):
        """
        Add a bird to the launch queue.
        
        Args:
            bird_type (str): Type of bird to add
        """
        self.bird_queue.append(bird_type)
    
    def spawn_next_bird(self):
        """
        Spawn the next bird from the queue.
        
        Returns:
            Bird: The spawned bird, or None if queue is empty
        """
        if not self.bird_queue:
            return None
        
        bird_type = self.bird_queue.pop(0)
        self.current_bird = self.create_bird(bird_type)
        self.birds.append(self.current_bird)
        self.all_active_birds.append(self.current_bird)
        
        return self.current_bird
    
    def launch_current_bird(self, velocity):
        """
        Launch the current bird.
        
        Args:
            velocity (tuple): (vx, vy) launch velocity
        
        Returns:
            bool: True if bird was launched, False otherwise
        """
        if self.current_bird is None:
            return False
        
        self.current_bird.launch(velocity)
        self.launched_birds.append(self.current_bird)
        self.current_bird = None
        
        return True
    
    def update(self, physics_engine, boundary):
        """
        Update all birds.
        
        Args:
            physics_engine: Physics engine for calculations
            boundary: Boundary object for collision checks
        """
        for bird in self.all_active_birds[:]:
            if bird.state == BirdState.FLYING:
                bird.update(physics_engine)
                
                if boundary.is_out_of_bottom(bird.y, bird.radius):
                    bird.land()
                    bird.y = boundary.get_ground_y() - bird.radius
                
                if boundary.is_out_of_bounds(bird.x, bird.y, bird.radius):
                    if bird.state != BirdState.LANDED:
                        bird.state = BirdState.DESTROYED
            
            if hasattr(bird, 'split_birds') and bird.split_birds:
                for split_bird in bird.split_birds:
                    if split_bird not in self.all_active_birds:
                        self.all_active_birds.append(split_bird)
    
    def draw(self, surface, camera_offset=(0, 0)):
        """
        Draw all birds.
        
        Args:
            surface: Pygame surface to draw on
            camera_offset: Camera offset (x, y)
        """
        for bird in self.all_active_birds:
            bird.draw(surface, camera_offset)
    
    def activate_current_bird_skill(self):
        """
        Activate the skill of the currently flying bird.
        
        Returns:
            bool: True if skill was activated, False otherwise
        """
        for bird in self.launched_birds:
            if bird.state == BirdState.FLYING and bird.can_activate_skill():
                return bird.activate_skill()
        
        return False
    
    def get_flying_birds(self):
        """
        Get all currently flying birds.
        
        Returns:
            list: List of flying Bird objects
        """
        return [bird for bird in self.all_active_birds if bird.state == BirdState.FLYING]
    
    def get_launched_birds(self):
        """
        Get all birds that have been launched.
        
        Returns:
            list: List of launched Bird objects
        """
        return self.launched_birds
    
    def are_all_birds_launched(self):
        """
        Check if all birds in the queue have been launched.
        
        Returns:
            bool: True if queue is empty and no current bird
        """
        return len(self.bird_queue) == 0 and self.current_bird is None
    
    def are_all_birds_settled(self):
        """
        Check if all launched birds have settled (landed or destroyed).
        
        Returns:
            bool: True if no birds are flying
        """
        for bird in self.all_active_birds:
            if bird.state == BirdState.FLYING:
                return False
        return True
    
    def reset(self):
        """
        Reset the bird manager to initial state.
        """
        self.birds = []
        self.current_bird = None
        self.launched_birds = []
        self.all_active_birds = []
    
    def clear_destroyed_birds(self):
        """
        Remove destroyed birds from the active list.
        """
        self.all_active_birds = [
            bird for bird in self.all_active_birds 
            if bird.state != BirdState.DESTROYED
        ]
    
    def set_spawn_position(self, x, y):
        """
        Set the default spawn position.
        
        Args:
            x (float): New X position
            y (float): New Y position
        """
        self.spawn_x = x
        self.spawn_y = y
