import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from blocks import BlockMaterial

LEVELS = {
    1: {
        'name': 'Level 1 - Introduction',
        'birds': ['red', 'red'],
        'blocks': [
            {'x': 700, 'y': 500, 'width': 50, 'height': 100, 'material': 'wood'},
            {'x': 800, 'y': 500, 'width': 50, 'height': 100, 'material': 'wood'},
            {'x': 700, 'y': 480, 'width': 150, 'height': 20, 'material': 'wood'},
        ],
        'pigs': [
            {'x': 775, 'y': 460, 'radius': 18, 'health': 50},
        ]
    },
    2: {
        'name': 'Level 2 - Two Pigs',
        'birds': ['red', 'red', 'blue'],
        'blocks': [
            {'x': 600, 'y': 500, 'width': 40, 'height': 100, 'material': 'wood'},
            {'x': 700, 'y': 500, 'width': 40, 'height': 100, 'material': 'wood'},
            {'x': 600, 'y': 480, 'width': 140, 'height': 20, 'material': 'wood'},
            {'x': 850, 'y': 500, 'width': 40, 'height': 100, 'material': 'ice'},
            {'x': 950, 'y': 500, 'width': 40, 'height': 100, 'material': 'ice'},
            {'x': 850, 'y': 480, 'width': 140, 'height': 20, 'material': 'ice'},
        ],
        'pigs': [
            {'x': 670, 'y': 460, 'radius': 18, 'health': 50},
            {'x': 920, 'y': 460, 'radius': 18, 'health': 50},
        ]
    },
    3: {
        'name': 'Level 3 - Stone Fortress',
        'birds': ['red', 'yellow', 'black'],
        'blocks': [
            {'x': 650, 'y': 480, 'width': 30, 'height': 120, 'material': 'stone'},
            {'x': 730, 'y': 480, 'width': 30, 'height': 120, 'material': 'stone'},
            {'x': 810, 'y': 480, 'width': 30, 'height': 120, 'material': 'stone'},
            {'x': 650, 'y': 460, 'width': 190, 'height': 20, 'material': 'stone'},
            {'x': 690, 'y': 360, 'width': 30, 'height': 100, 'material': 'stone'},
            {'x': 770, 'y': 360, 'width': 30, 'height': 100, 'material': 'stone'},
            {'x': 690, 'y': 340, 'width': 110, 'height': 20, 'material': 'stone'},
        ],
        'pigs': [
            {'x': 725, 'y': 440, 'radius': 18, 'health': 50},
            {'x': 745, 'y': 320, 'radius': 18, 'health': 50},
        ]
    },
    4: {
        'name': 'Level 4 - Pyramid',
        'birds': ['red', 'blue', 'yellow', 'black'],
        'blocks': [
            {'x': 600, 'y': 500, 'width': 40, 'height': 100, 'material': 'wood'},
            {'x': 680, 'y': 500, 'width': 40, 'height': 100, 'material': 'wood'},
            {'x': 760, 'y': 500, 'width': 40, 'height': 100, 'material': 'wood'},
            {'x': 840, 'y': 500, 'width': 40, 'height': 100, 'material': 'wood'},
            {'x': 600, 'y': 480, 'width': 280, 'height': 20, 'material': 'wood'},
            {'x': 640, 'y': 380, 'width': 40, 'height': 100, 'material': 'wood'},
            {'x': 720, 'y': 380, 'width': 40, 'height': 100, 'material': 'wood'},
            {'x': 800, 'y': 380, 'width': 40, 'height': 100, 'material': 'wood'},
            {'x': 640, 'y': 360, 'width': 200, 'height': 20, 'material': 'wood'},
            {'x': 680, 'y': 260, 'width': 40, 'height': 100, 'material': 'stone'},
            {'x': 760, 'y': 260, 'width': 40, 'height': 100, 'material': 'stone'},
            {'x': 680, 'y': 240, 'width': 120, 'height': 20, 'material': 'stone'},
        ],
        'pigs': [
            {'x': 660, 'y': 460, 'radius': 18, 'health': 50},
            {'x': 780, 'y': 460, 'radius': 18, 'health': 50},
            {'x': 740, 'y': 220, 'radius': 18, 'health': 80},
        ]
    },
    5: {
        'name': 'Level 5 - Final Challenge',
        'birds': ['red', 'blue', 'blue', 'yellow', 'black'],
        'blocks': [
            {'x': 500, 'y': 500, 'width': 40, 'height': 100, 'material': 'ice'},
            {'x': 580, 'y': 500, 'width': 40, 'height': 100, 'material': 'ice'},
            {'x': 500, 'y': 480, 'width': 120, 'height': 20, 'material': 'ice'},
            {'x': 700, 'y': 480, 'width': 30, 'height': 120, 'material': 'stone'},
            {'x': 780, 'y': 480, 'width': 30, 'height': 120, 'material': 'stone'},
            {'x': 860, 'y': 480, 'width': 30, 'height': 120, 'material': 'stone'},
            {'x': 700, 'y': 460, 'width': 190, 'height': 20, 'material': 'stone'},
            {'x': 740, 'y': 360, 'width': 30, 'height': 100, 'material': 'stone'},
            {'x': 820, 'y': 360, 'width': 30, 'height': 100, 'material': 'stone'},
            {'x': 740, 'y': 340, 'width': 110, 'height': 20, 'material': 'stone'},
            {'x': 950, 'y': 500, 'width': 40, 'height': 100, 'material': 'wood'},
            {'x': 1030, 'y': 500, 'width': 40, 'height': 100, 'material': 'wood'},
            {'x': 950, 'y': 480, 'width': 120, 'height': 20, 'material': 'wood'},
        ],
        'pigs': [
            {'x': 560, 'y': 460, 'radius': 18, 'health': 50},
            {'x': 755, 'y': 440, 'radius': 18, 'health': 50},
            {'x': 795, 'y': 320, 'radius': 18, 'health': 80},
            {'x': 1010, 'y': 460, 'radius': 18, 'health': 50},
        ]
    }
}

class LevelLoader:
    """
    Loader class for loading game levels.
    """
    
    def __init__(self):
        """
        Initialize the level loader.
        """
        self.current_level = 1
        self.levels = LEVELS
    
    def get_level(self, level_number):
        """
        Get level data by number.
        
        Args:
            level_number (int): Level number
        
        Returns:
            dict: Level data or None if not found
        """
        return self.levels.get(level_number)
    
    def get_current_level(self):
        """
        Get the current level data.
        
        Returns:
            dict: Current level data
        """
        return self.get_level(self.current_level)
    
    def set_current_level(self, level_number):
        """
        Set the current level.
        
        Args:
            level_number (int): Level number
        
        Returns:
            bool: True if level exists, False otherwise
        """
        if level_number in self.levels:
            self.current_level = level_number
            return True
        return False
    
    def next_level(self):
        """
        Move to the next level.
        
        Returns:
            bool: True if next level exists, False if at last level
        """
        if self.current_level + 1 in self.levels:
            self.current_level += 1
            return True
        return False
    
    def has_next_level(self):
        """
        Check if there is a next level.
        
        Returns:
            bool: True if next level exists
        """
        return self.current_level + 1 in self.levels
    
    def get_total_levels(self):
        """
        Get the total number of levels.
        
        Returns:
            int: Total number of levels
        """
        return len(self.levels)
    
    def get_level_birds(self, level_number=None):
        """
        Get the bird types for a level.
        
        Args:
            level_number (int): Level number (uses current level if None)
        
        Returns:
            list: List of bird type strings
        """
        level = self.get_level(level_number or self.current_level)
        if level:
            return level.get('birds', [])
        return []
    
    def get_level_blocks(self, level_number=None):
        """
        Get the block definitions for a level.
        
        Args:
            level_number (int): Level number (uses current level if None)
        
        Returns:
            list: List of block definition dictionaries
        """
        level = self.get_level(level_number or self.current_level)
        if level:
            return level.get('blocks', [])
        return []
    
    def get_level_pigs(self, level_number=None):
        """
        Get the pig definitions for a level.
        
        Args:
            level_number (int): Level number (uses current level if None)
        
        Returns:
            list: List of pig definition dictionaries
        """
        level = self.get_level(level_number or self.current_level)
        if level:
            return level.get('pigs', [])
        return []
    
    def get_level_name(self, level_number=None):
        """
        Get the name of a level.
        
        Args:
            level_number (int): Level number (uses current level if None)
        
        Returns:
            str: Level name
        """
        level = self.get_level(level_number or self.current_level)
        if level:
            return level.get('name', f'Level {level_number or self.current_level}')
        return f'Level {level_number or self.current_level}'
    
    def load_level_to_managers(self, bird_manager, block_manager, pig_manager, level_number=None):
        """
        Load a level into the managers.
        
        Args:
            bird_manager: BirdManager instance
            block_manager: BlockManager instance
            pig_manager: PigManager instance
            level_number (int): Level number (uses current level if None)
        """
        level = self.get_level(level_number or self.current_level)
        if not level:
            return
        
        bird_manager.reset()
        for bird_type in level.get('birds', []):
            bird_manager.add_bird_to_queue(bird_type)
        bird_manager.spawn_next_bird()
        
        block_manager.clear()
        block_manager.add_blocks_from_layout(level.get('blocks', []))
        
        pig_manager.clear()
        pig_manager.add_pigs_from_layout(level.get('pigs', []))
