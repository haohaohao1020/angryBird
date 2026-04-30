from .constants import *
from .math_tools import *

class PhysicsEngine:
    """
    Main physics engine that manages all physics calculations for the game.
    """
    
    def __init__(self):
        """
        Initialize the physics engine with default parameters.
        """
        self.gravity = GRAVITY
        self.air_resistance = AIR_RESISTANCE
        self.velocity_damping = VELOCITY_DAMPING
        self.max_drag_distance = MAX_DRAG_DISTANCE
    
    def update_position(self, position, velocity, dt=1):
        """
        Update the position of an object based on its velocity.
        
        Args:
            position (tuple): Current position (x, y)
            velocity (tuple): Current velocity (vx, vy)
            dt (float): Time step (default 1)
        
        Returns:
            tuple: New position (x, y)
        """
        x, y = position
        vx, vy = velocity
        
        new_x = x + vx * dt
        new_y = y + vy * dt
        
        return (new_x, new_y)
    
    def update_velocity(self, velocity, apply_gravity=True, dt=1):
        """
        Update the velocity of an object with gravity and air resistance.
        
        Args:
            velocity (tuple): Current velocity (vx, vy)
            apply_gravity (bool): Whether to apply gravity
            dt (float): Time step (default 1)
        
        Returns:
            tuple: New velocity (vx, vy)
        """
        vx, vy = velocity
        
        if apply_gravity:
            vy += self.gravity * dt
        
        vx *= (1 - self.air_resistance)
        vy *= (1 - self.air_resistance)
        
        vx *= self.velocity_damping
        vy *= self.velocity_damping
        
        return (vx, vy)
    
    def calculate_trajectory(self, start_position, initial_velocity, steps=100):
        """
        Calculate the trajectory of an object given initial conditions.
        
        Args:
            start_position (tuple): Starting position (x, y)
            initial_velocity (tuple): Initial velocity (vx, vy)
            steps (int): Number of steps to calculate
        
        Returns:
            list: List of positions [(x1, y1), (x2, y2), ...]
        """
        trajectory = []
        current_pos = start_position
        current_vel = initial_velocity
        
        for _ in range(steps):
            trajectory.append(current_pos)
            current_pos = self.update_position(current_pos, current_vel)
            current_vel = self.update_velocity(current_vel)
        
        return trajectory
    
    def check_velocity_magnitude(self, velocity):
        """
        Check if the velocity magnitude is within acceptable range.
        
        Args:
            velocity (tuple): Current velocity (vx, vy)
        
        Returns:
            bool: True if velocity is too low (should stop), False otherwise
        """
        magnitude, _ = components_to_vector(velocity[0], velocity[1])
        return magnitude < MIN_VELOCITY
    
    def reset_parameters(self):
        """
        Reset all physics parameters to their default values.
        """
        self.gravity = GRAVITY
        self.air_resistance = AIR_RESISTANCE
        self.velocity_damping = VELOCITY_DAMPING
        self.max_drag_distance = MAX_DRAG_DISTANCE
