import pygame

class InputHandler:
    """
    Handles mouse input for the slingshot interaction.
    """
    
    def __init__(self, slingshot):
        """
        Initialize the input handler.
        
        Args:
            slingshot (Slingshot): The slingshot to control
        """
        self.slingshot = slingshot
        self.is_dragging = False
        self.drag_start_pos = None
    
    def handle_event(self, event):
        """
        Handle a pygame event.
        
        Args:
            event (pygame.event.Event): Pygame event to handle
        
        Returns:
            dict: A dictionary containing action information:
                  - 'action': 'drag_start', 'drag_update', 'launch', or None
                  - 'velocity': Launch velocity if action is 'launch'
                  - 'position': Current drag position
        """
        result = {'action': None, 'velocity': None, 'position': None}
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                mouse_pos = pygame.mouse.get_pos()
                if self.slingshot.is_point_on_bird(mouse_pos) and not self.slingshot.is_launched:
                    self.is_dragging = True
                    self.drag_start_pos = mouse_pos
                    self.slingshot.start_drag(mouse_pos)
                    result['action'] = 'drag_start'
                    result['position'] = mouse_pos
        
        elif event.type == pygame.MOUSEMOTION:
            if self.is_dragging:
                mouse_pos = pygame.mouse.get_pos()
                self.slingshot.update_drag_position(mouse_pos)
                result['action'] = 'drag_update'
                result['position'] = mouse_pos
        
        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1 and self.is_dragging:
                self.is_dragging = False
                velocity = self.slingshot.release()
                result['action'] = 'launch'
                result['velocity'] = velocity
        
        return result
    
    def update(self):
        """
        Update the input handler state.
        Call this every frame to ensure mouse position is tracked.
        """
        if self.is_dragging:
            mouse_pos = pygame.mouse.get_pos()
            self.slingshot.update_drag_position(mouse_pos)
    
    def is_dragging_active(self):
        """
        Check if dragging is currently active.
        
        Returns:
            bool: True if dragging
        """
        return self.is_dragging
    
    def reset(self):
        """
        Reset the input handler state.
        """
        self.is_dragging = False
        self.drag_start_pos = None
        self.slingshot.reset()
    
    def get_drag_distance(self):
        """
        Get the current drag distance from the start position.
        
        Returns:
            float: Drag distance, or 0 if not dragging
        """
        if not self.is_dragging or self.drag_start_pos is None:
            return 0
        
        import math
        mouse_pos = pygame.mouse.get_pos()
        dx = mouse_pos[0] - self.drag_start_pos[0]
        dy = mouse_pos[1] - self.drag_start_pos[1]
        return math.sqrt(dx**2 + dy**2)
    
    def get_launch_info(self):
        """
        Get information about the current potential launch.
        
        Returns:
            dict: Dictionary containing 'power' (0.0-1.0) and 'angle' (radians)
        """
        return {
            'power': self.slingshot.get_launch_power(),
            'angle': self.slingshot.get_launch_angle()
        }
