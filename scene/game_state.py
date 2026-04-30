from enum import Enum

class GamePhase(Enum):
    IDLE = 0
    AIMING = 1
    FLYING = 2
    WAITING = 3
    LEVEL_COMPLETE = 4
    LEVEL_FAILED = 5
    PAUSED = 6

class GameState:
    """
    Manages the game state and transitions between phases.
    """
    
    def __init__(self):
        """
        Initialize the game state.
        """
        self.phase = GamePhase.IDLE
        self.score = 0
        self.birds_used = 0
        self.pigs_destroyed = 0
        self.blocks_destroyed = 0
        
        self.wait_timer = 0
        self.wait_duration = 60
    
    def get_phase(self):
        """
        Get the current game phase.
        
        Returns:
            GamePhase: Current game phase
        """
        return self.phase
    
    def set_phase(self, phase):
        """
        Set the game phase.
        
        Args:
            phase (GamePhase): New game phase
        """
        self.phase = phase
        
        if phase == GamePhase.WAITING:
            self.wait_timer = self.wait_duration
    
    def is_idle(self):
        """
        Check if game is in idle phase.
        
        Returns:
            bool: True if idle
        """
        return self.phase == GamePhase.IDLE
    
    def is_aiming(self):
        """
        Check if game is in aiming phase.
        
        Returns:
            bool: True if aiming
        """
        return self.phase == GamePhase.AIMING
    
    def is_flying(self):
        """
        Check if game is in flying phase.
        
        Returns:
            bool: True if flying
        """
        return self.phase == GamePhase.FLYING
    
    def is_waiting(self):
        """
        Check if game is in waiting phase.
        
        Returns:
            bool: True if waiting
        """
        return self.phase == GamePhase.WAITING
    
    def is_level_complete(self):
        """
        Check if level is complete.
        
        Returns:
            bool: True if level complete
        """
        return self.phase == GamePhase.LEVEL_COMPLETE
    
    def is_level_failed(self):
        """
        Check if level is failed.
        
        Returns:
            bool: True if level failed
        """
        return self.phase == GamePhase.LEVEL_FAILED
    
    def is_paused(self):
        """
        Check if game is paused.
        
        Returns:
            bool: True if paused
        """
        return self.phase == GamePhase.PAUSED
    
    def update_wait_timer(self):
        """
        Update the wait timer.
        
        Returns:
            bool: True if wait timer has finished
        """
        if self.phase == GamePhase.WAITING:
            self.wait_timer -= 1
            if self.wait_timer <= 0:
                return True
        return False
    
    def add_score(self, points):
        """
        Add points to the score.
        
        Args:
            points (int): Points to add
        """
        self.score += points
    
    def increment_birds_used(self):
        """
        Increment the birds used counter.
        """
        self.birds_used += 1
    
    def increment_pigs_destroyed(self, count=1):
        """
        Increment the pigs destroyed counter.
        
        Args:
            count (int): Number of pigs destroyed
        """
        self.pigs_destroyed += count
        self.add_score(5000 * count)
    
    def increment_blocks_destroyed(self, count=1):
        """
        Increment the blocks destroyed counter.
        
        Args:
            count (int): Number of blocks destroyed
        """
        self.blocks_destroyed += count
        self.add_score(500 * count)
    
    def get_score(self):
        """
        Get the current score.
        
        Returns:
            int: Current score
        """
        return self.score
    
    def get_birds_used(self):
        """
        Get the number of birds used.
        
        Returns:
            int: Number of birds used
        """
        return self.birds_used
    
    def get_pigs_destroyed(self):
        """
        Get the number of pigs destroyed.
        
        Returns:
            int: Number of pigs destroyed
        """
        return self.pigs_destroyed
    
    def get_blocks_destroyed(self):
        """
        Get the number of blocks destroyed.
        
        Returns:
            int: Number of blocks destroyed
        """
        return self.blocks_destroyed
    
    def reset(self):
        """
        Reset the game state for a new level.
        """
        self.phase = GamePhase.IDLE
        self.score = 0
        self.birds_used = 0
        self.pigs_destroyed = 0
        self.blocks_destroyed = 0
        self.wait_timer = 0
