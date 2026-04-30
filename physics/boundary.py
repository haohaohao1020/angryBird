from .math_tools import clamp

class Boundary:
    """
    Class for handling boundary detection and management.
    """
    
    def __init__(self, screen_width, screen_height, ground_height=100):
        """
        Initialize the boundary manager.
        
        Args:
            screen_width (int): Width of the screen
            screen_height (int): Height of the screen
            ground_height (int): Height of the ground from the bottom
        """
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.ground_height = ground_height
        
        self.left_boundary = 0
        self.right_boundary = screen_width
        self.top_boundary = 0
        self.bottom_boundary = screen_height - ground_height
    
    def is_out_of_bounds(self, x, y, radius=0):
        """
        Check if a point (or circle) is out of screen bounds.
        
        Args:
            x (float): X position
            y (float): Y position
            radius (float): Radius for circle bounds check
        
        Returns:
            bool: True if out of bounds, False otherwise
        """
        if x + radius < self.left_boundary:
            return True
        if x - radius > self.right_boundary:
            return True
        if y + radius < self.top_boundary:
            return True
        if y - radius > self.bottom_boundary:
            return True
        
        return False
    
    def is_out_of_left(self, x, radius=0):
        """
        Check if object is out of left boundary.
        
        Args:
            x (float): X position
            radius (float): Radius for circle bounds check
        
        Returns:
            bool: True if out of left boundary
        """
        return x + radius < self.left_boundary
    
    def is_out_of_right(self, x, radius=0):
        """
        Check if object is out of right boundary.
        
        Args:
            x (float): X position
            radius (float): Radius for circle bounds check
        
        Returns:
            bool: True if out of right boundary
        """
        return x - radius > self.right_boundary
    
    def is_out_of_top(self, y, radius=0):
        """
        Check if object is out of top boundary.
        
        Args:
            y (float): Y position
            radius (float): Radius for circle bounds check
        
        Returns:
            bool: True if out of top boundary
        """
        return y + radius < self.top_boundary
    
    def is_out_of_bottom(self, y, radius=0):
        """
        Check if object is out of bottom boundary (landed on ground).
        
        Args:
            y (float): Y position
            radius (float): Radius for circle bounds check
        
        Returns:
            bool: True if out of bottom boundary (landed)
        """
        return y - radius > self.bottom_boundary
    
    def is_above_ground(self, y, radius=0):
        """
        Check if object is above the ground.
        
        Args:
            y (float): Y position
            radius (float): Radius for circle bounds check
        
        Returns:
            bool: True if above ground, False if on or below ground
        """
        return y + radius < self.bottom_boundary
    
    def clamp_to_bounds(self, x, y, radius=0):
        """
        Clamp position to stay within screen bounds.
        
        Args:
            x (float): X position
            y (float): Y position
            radius (float): Radius for circle bounds check
        
        Returns:
            tuple: (clamped_x, clamped_y)
        """
        clamped_x = clamp(x, self.left_boundary + radius, self.right_boundary - radius)
        clamped_y = clamp(y, self.top_boundary + radius, self.bottom_boundary - radius)
        
        return (clamped_x, clamped_y)
    
    def get_ground_y(self):
        """
        Get the Y position of the ground.
        
        Returns:
            float: Ground Y position
        """
        return self.bottom_boundary
    
    def update_boundaries(self, screen_width=None, screen_height=None, ground_height=None):
        """
        Update boundary values.
        
        Args:
            screen_width (int): New screen width
            screen_height (int): New screen height
            ground_height (int): New ground height
        """
        if screen_width is not None:
            self.screen_width = screen_width
            self.right_boundary = screen_width
        
        if screen_height is not None:
            self.screen_height = screen_height
        
        if ground_height is not None:
            self.ground_height = ground_height
        
        if screen_height is not None or ground_height is not None:
            self.bottom_boundary = self.screen_height - self.ground_height
