class GameConfig:
    """
    Configuration class for game settings.
    """
    
    SCREEN_WIDTH = 1200
    SCREEN_HEIGHT = 700
    GROUND_HEIGHT = 100
    FPS = 60
    
    SKY_COLOR = (135, 206, 235)
    GROUND_COLOR = (34, 139, 34)
    GROUND_DARK_COLOR = (20, 100, 20)
    
    SLINGSHOT_ANCHOR_X = 200
    SLINGSHOT_ANCHOR_Y = 450
    
    CAMERA_MIN_X = -200
    CAMERA_MAX_X = 1200
    
    BIRD_TYPES_PER_LEVEL = ['red', 'blue', 'yellow', 'black']
    
    @classmethod
    def get_ground_y(cls):
        """
        Get the Y position of the ground.
        
        Returns:
            float: Ground Y position
        """
        return cls.SCREEN_HEIGHT - cls.GROUND_HEIGHT
    
    @classmethod
    def set_screen_size(cls, width, height):
        """
        Set the screen size.
        
        Args:
            width (int): New screen width
            height (int): New screen height
        """
        cls.SCREEN_WIDTH = width
        cls.SCREEN_HEIGHT = height
    
    @classmethod
    def set_fps(cls, fps):
        """
        Set the game FPS.
        
        Args:
            fps (int): New FPS value
        """
        cls.FPS = fps
