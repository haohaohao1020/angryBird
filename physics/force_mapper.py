import math
from .constants import *
from .math_tools import *

class ForceMapper:
    """
    Class for mapping mouse drag distance and angle to bird launch velocity.
    """
    
    def __init__(self):
        """
        Initialize the force mapper with default parameters.
        """
        self.max_drag_distance = MAX_DRAG_DISTANCE
        self.max_velocity = MAX_VELOCITY
        self.force_multiplier = 0.2
    
    def map_drag_to_velocity(self, anchor_point, drag_point):
        """
        Map mouse drag distance and angle to launch velocity.
        
        Args:
            anchor_point (tuple): The anchor point of the slingshot (x, y)
            drag_point (tuple): The current mouse/drag position (x, y)
        
        Returns:
            tuple: (vx, vy) launch velocity components
        """
        dx = anchor_point[0] - drag_point[0]
        dy = anchor_point[1] - drag_point[1]
        
        distance = math.sqrt(dx**2 + dy**2)
        
        if distance > self.max_drag_distance:
            ratio = self.max_drag_distance / distance
            dx *= ratio
            dy *= ratio
            distance = self.max_drag_distance
        
        normalized_distance = distance / self.max_drag_distance
        velocity_magnitude = normalized_distance * self.max_velocity
        
        angle = math.atan2(dy, dx)
        
        vx = velocity_magnitude * math.cos(angle)
        vy = velocity_magnitude * math.sin(angle)
        
        return (vx, vy)
    
    def calculate_drag_angle(self, anchor_point, drag_point):
        """
        Calculate the angle of the drag relative to the anchor point.
        
        Args:
            anchor_point (tuple): The anchor point of the slingshot (x, y)
            drag_point (tuple): The current mouse/drag position (x, y)
        
        Returns:
            float: Angle in radians
        """
        dx = anchor_point[0] - drag_point[0]
        dy = anchor_point[1] - drag_point[1]
        
        return math.atan2(dy, dx)
    
    def calculate_drag_distance(self, anchor_point, drag_point):
        """
        Calculate the distance of the drag from the anchor point.
        
        Args:
            anchor_point (tuple): The anchor point of the slingshot (x, y)
            drag_point (tuple): The current mouse/drag position (x, y)
        
        Returns:
            float: Distance from anchor point
        """
        dx = anchor_point[0] - drag_point[0]
        dy = anchor_point[1] - drag_point[1]
        
        return math.sqrt(dx**2 + dy**2)
    
    def clamp_drag_point(self, anchor_point, drag_point):
        """
        Clamp the drag point to stay within maximum drag distance.
        
        Args:
            anchor_point (tuple): The anchor point of the slingshot (x, y)
            drag_point (tuple): The current mouse/drag position (x, y)
        
        Returns:
            tuple: Clamped drag position (x, y)
        """
        dx = anchor_point[0] - drag_point[0]
        dy = anchor_point[1] - drag_point[1]
        
        distance = math.sqrt(dx**2 + dy**2)
        
        if distance > self.max_drag_distance:
            ratio = self.max_drag_distance / distance
            clamped_dx = dx * ratio
            clamped_dy = dy * ratio
            
            return (
                anchor_point[0] - clamped_dx,
                anchor_point[1] - clamped_dy
            )
        
        return drag_point
    
    def get_launch_power_percentage(self, anchor_point, drag_point):
        """
        Get the launch power as a percentage of maximum.
        
        Args:
            anchor_point (tuple): The anchor point of the slingshot (x, y)
            drag_point (tuple): The current mouse/drag position (x, y)
        
        Returns:
            float: Power percentage (0.0 to 1.0)
        """
        distance = self.calculate_drag_distance(anchor_point, drag_point)
        return min(distance / self.max_drag_distance, 1.0)
    
    def set_parameters(self, max_drag_distance=None, max_velocity=None, force_multiplier=None):
        """
        Update force mapping parameters.
        
        Args:
            max_drag_distance (float): Maximum drag distance
            max_velocity (float): Maximum launch velocity
            force_multiplier (float): Force multiplier
        """
        if max_drag_distance is not None:
            self.max_drag_distance = max_drag_distance
        
        if max_velocity is not None:
            self.max_velocity = max_velocity
        
        if force_multiplier is not None:
            self.force_multiplier = force_multiplier
