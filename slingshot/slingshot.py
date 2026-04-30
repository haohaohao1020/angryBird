import pygame
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from physics import ForceMapper, calculate_distance

class Slingshot:
    """
    Slingshot class that handles drawing, stretching, and launching.
    """
    
    def __init__(self, anchor_x, anchor_y):
        """
        Initialize the slingshot.
        
        Args:
            anchor_x (int): X position of the slingshot anchor
            anchor_y (int): Y position of the slingshot anchor
        """
        self.anchor_x = anchor_x
        self.anchor_y = anchor_y
        
        self.bird_position = (anchor_x, anchor_y)
        self.is_being_dragged = False
        self.is_launched = False
        
        self.force_mapper = ForceMapper()
        
        self.frame_color = (139, 69, 19)
        self.elastic_color = (218, 165, 32)
        self.frame_width = 8
        self.elastic_width = 4
    
    def draw(self, surface):
        """
        Draw the slingshot on the surface.
        
        Args:
            surface (pygame.Surface): Surface to draw on
        """
        self._draw_frame(surface)
        self._draw_elastic(surface)
    
    def _draw_frame(self, surface):
        """
        Draw the slingshot frame (the Y-shaped wooden structure).
        
        Args:
            surface (pygame.Surface): Surface to draw on
        """
        pygame.draw.line(
            surface,
            self.frame_color,
            (self.anchor_x - 20, self.anchor_y + 50),
            (self.anchor_x - 10, self.anchor_y - 20),
            self.frame_width
        )
        
        pygame.draw.line(
            surface,
            self.frame_color,
            (self.anchor_x + 20, self.anchor_y + 50),
            (self.anchor_x + 10, self.anchor_y - 20),
            self.frame_width
        )
        
        pygame.draw.line(
            surface,
            self.frame_color,
            (self.anchor_x - 20, self.anchor_y + 50),
            (self.anchor_x + 20, self.anchor_y + 50),
            self.frame_width
        )
    
    def _draw_elastic(self, surface):
        """
        Draw the elastic bands of the slingshot.
        
        Args:
            surface (pygame.Surface): Surface to draw on
        """
        left_attach = (self.anchor_x - 10, self.anchor_y - 20)
        right_attach = (self.anchor_x + 10, self.anchor_y - 20)
        
        pygame.draw.line(
            surface,
            self.elastic_color,
            left_attach,
            self.bird_position,
            self.elastic_width
        )
        
        pygame.draw.line(
            surface,
            self.elastic_color,
            right_attach,
            self.bird_position,
            self.elastic_width
        )
    
    def start_drag(self, mouse_position):
        """
        Start dragging the slingshot.
        
        Args:
            mouse_position (tuple): Current mouse position (x, y)
        """
        self.is_being_dragged = True
        self.is_launched = False
        self.update_drag_position(mouse_position)
    
    def update_drag_position(self, mouse_position):
        """
        Update the bird position during drag.
        
        Args:
            mouse_position (tuple): Current mouse position (x, y)
        """
        if self.is_being_dragged:
            self.bird_position = self.force_mapper.clamp_drag_point(
                (self.anchor_x, self.anchor_y),
                mouse_position
            )
    
    def release(self):
        """
        Release the slingshot and calculate launch velocity.
        
        Returns:
            tuple: (vx, vy) launch velocity, or None if not being dragged
        """
        if not self.is_being_dragged:
            return None
        
        self.is_being_dragged = False
        self.is_launched = True
        
        velocity = self.force_mapper.map_drag_to_velocity(
            (self.anchor_x, self.anchor_y),
            self.bird_position
        )
        
        return velocity
    
    def reset(self):
        """
        Reset the slingshot to initial state.
        """
        self.bird_position = (self.anchor_x, self.anchor_y)
        self.is_being_dragged = False
        self.is_launched = False
    
    def get_launch_power(self):
        """
        Get the current launch power percentage.
        
        Returns:
            float: Power percentage (0.0 to 1.0)
        """
        return self.force_mapper.get_launch_power_percentage(
            (self.anchor_x, self.anchor_y),
            self.bird_position
        )
    
    def get_launch_angle(self):
        """
        Get the current launch angle.
        
        Returns:
            float: Angle in radians
        """
        return self.force_mapper.calculate_drag_angle(
            (self.anchor_x, self.anchor_y),
            self.bird_position
        )
    
    def is_point_on_bird(self, position, bird_radius=20):
        """
        Check if a point is on the bird position.
        
        Args:
            position (tuple): Position to check (x, y)
            bird_radius (int): Radius of the bird for collision check
        
        Returns:
            bool: True if position is on the bird
        """
        distance = calculate_distance(position, self.bird_position)
        return distance <= bird_radius
    
    def set_anchor_position(self, x, y):
        """
        Set the anchor position of the slingshot.
        
        Args:
            x (int): New X position
            y (int): New Y position
        """
        self.anchor_x = x
        self.anchor_y = y
        
        if not self.is_being_dragged and not self.is_launched:
            self.bird_position = (x, y)
