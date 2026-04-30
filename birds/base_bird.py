from enum import Enum
import math

class BirdState(Enum):
    IDLE = 0
    DRAGGING = 1
    FLYING = 2
    LANDED = 3
    DESTROYED = 4

class Bird:
    """
    Base Bird class with core functionality.
    """
    
    def __init__(self, x, y, radius=15):
        """
        Initialize a bird.
        
        Args:
            x (float): Initial X position
            y (float): Initial Y position
            radius (float): Bird radius
        """
        self.x = x
        self.y = y
        self.radius = radius
        self.vx = 0
        self.vy = 0
        self.state = BirdState.IDLE
        
        self.color = (255, 0, 0)
        self.has_skill_used = False
        self.skill_cooldown = 0
        self.rotation = 0
        self.gravity_enabled = True
    
    def update(self, physics_engine=None):
        """
        Update bird position and state.
        
        Args:
            physics_engine: Physics engine to use for calculations
        """
        if self.state != BirdState.FLYING:
            return
        
        if physics_engine:
            self.x, self.y = physics_engine.update_position(
                (self.x, self.y),
                (self.vx, self.vy)
            )
            self.vx, self.vy = physics_engine.update_velocity(
                (self.vx, self.vy),
                apply_gravity=self.gravity_enabled
            )
        else:
            self.x += self.vx
            self.y += self.vy
            if self.gravity_enabled:
                self.vy += 0.5
        
        self._update_rotation()
    
    def _update_rotation(self):
        """
        Update bird rotation based on velocity.
        """
        if abs(self.vx) > 0.1 or abs(self.vy) > 0.1:
            self.rotation = math.atan2(self.vy, self.vx)
    
    def draw(self, surface, camera_offset=(0, 0)):
        """
        Draw the bird on the surface.
        
        Args:
            surface: Pygame surface to draw on
            camera_offset: Camera offset (x, y)
        """
        import pygame
        
        if self.state == BirdState.DESTROYED:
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
            (255, 255, 255),
            (screen_x - 5, screen_y - 3),
            4
        )
        pygame.draw.circle(
            surface,
            (0, 0, 0),
            (screen_x - 4, screen_y - 3),
            2
        )
    
    def launch(self, velocity):
        """
        Launch the bird with given velocity.
        
        Args:
            velocity (tuple): (vx, vy) launch velocity
        """
        self.vx, self.vy = velocity
        self.state = BirdState.FLYING
        self.has_skill_used = False
    
    def land(self):
        """
        Handle bird landing.
        """
        self.state = BirdState.LANDED
        self.vx = 0
        self.vy = 0
    
    def reset(self, x, y):
        """
        Reset the bird to initial position.
        
        Args:
            x (float): New X position
            y (float): New Y position
        """
        self.x = x
        self.y = y
        self.vx = 0
        self.vy = 0
        self.state = BirdState.IDLE
        self.has_skill_used = False
        self.rotation = 0
    
    def activate_skill(self):
        """
        Activate the bird's special skill.
        Override this in subclasses.
        
        Returns:
            bool: True if skill was activated, False if already used
        """
        if self.has_skill_used or self.state != BirdState.FLYING:
            return False
        
        self.has_skill_used = True
        return True
    
    def can_activate_skill(self):
        """
        Check if the bird can activate its skill.
        
        Returns:
            bool: True if skill can be activated
        """
        return not self.has_skill_used and self.state == BirdState.FLYING
    
    def get_position(self):
        """
        Get the bird's position.
        
        Returns:
            tuple: (x, y) position
        """
        return (self.x, self.y)
    
    def get_velocity(self):
        """
        Get the bird's velocity.
        
        Returns:
            tuple: (vx, vy) velocity
        """
        return (self.vx, self.vy)
    
    def set_position(self, x, y):
        """
        Set the bird's position.
        
        Args:
            x (float): New X position
            y (float): New Y position
        """
        self.x = x
        self.y = y
    
    def stop_movement(self):
        """
        Stop the bird's movement.
        """
        self.vx = 0
        self.vy = 0
