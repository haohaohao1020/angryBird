import math
from .constants import *
from .math_tools import *

class Trajectory:
    """
    Class for calculating and managing projectile trajectories.
    """
    
    def __init__(self):
        """
        Initialize the trajectory calculator.
        """
        self.gravity = GRAVITY
        self.air_resistance = AIR_RESISTANCE
    
    def calculate_trajectory_points(self, start_x, start_y, vx, vy, max_points=100):
        """
        Calculate trajectory points for a projectile.
        
        Args:
            start_x (float): Starting X position
            start_y (float): Starting Y position
            vx (float): Initial X velocity
            vy (float): Initial Y velocity
            max_points (int): Maximum number of points to calculate
        
        Returns:
            list: List of (x, y) tuples representing trajectory points
        """
        points = []
        x = start_x
        y = start_y
        current_vx = vx
        current_vy = vy
        
        for _ in range(max_points):
            points.append((x, y))
            
            x += current_vx
            y += current_vy
            
            current_vy += self.gravity
            current_vx *= (1 - self.air_resistance)
            current_vy *= (1 - self.air_resistance)
        
        return points
    
    def predict_landing_position(self, start_x, start_y, vx, vy, ground_y):
        """
        Predict where the projectile will land.
        
        Args:
            start_x (float): Starting X position
            start_y (float): Starting Y position
            vx (float): Initial X velocity
            vy (float): Initial Y velocity
            ground_y (float): Y position of the ground
        
        Returns:
            tuple: (landing_x, landing_y) or None if it never lands
        """
        x = start_x
        y = start_y
        current_vx = vx
        current_vy = vy
        
        max_iterations = 1000
        iterations = 0
        
        while iterations < max_iterations:
            if y >= ground_y:
                return (x, ground_y)
            
            x += current_vx
            y += current_vy
            
            current_vy += self.gravity
            current_vx *= (1 - self.air_resistance)
            current_vy *= (1 - self.air_resistance)
            
            iterations += 1
        
        return None
    
    def calculate_max_height(self, start_y, vy):
        """
        Calculate the maximum height the projectile will reach.
        
        Args:
            start_y (float): Starting Y position
            vy (float): Initial Y velocity
        
        Returns:
            float: Maximum height
        """
        if vy >= 0:
            return start_y
        
        time_to_peak = abs(vy) / self.gravity
        max_height = start_y + vy * time_to_peak + 0.5 * self.gravity * time_to_peak**2
        
        return max_height
    
    def estimate_flight_time(self, start_y, vy, ground_y):
        """
        Estimate the total flight time until landing.
        
        Args:
            start_y (float): Starting Y position
            vy (float): Initial Y velocity
            ground_y (float): Y position of the ground
        
        Returns:
            float: Estimated flight time in frames
        """
        time = 0
        y = start_y
        current_vy = vy
        
        while y < ground_y:
            y += current_vy
            current_vy += self.gravity
            time += 1
            
            if time > 1000:
                break
        
        return time
