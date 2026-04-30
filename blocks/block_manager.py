from .block import Block, BlockMaterial

class BlockManager:
    """
    Manager class for handling all blocks in the game.
    """
    
    def __init__(self):
        """
        Initialize the block manager.
        """
        self.blocks = []
    
    def add_block(self, x, y, width, height, material=BlockMaterial.WOOD):
        """
        Add a new block to the manager.
        
        Args:
            x (float): X position
            y (float): Y position
            width (float): Block width
            height (float): Block height
            material (BlockMaterial): Block material
        
        Returns:
            Block: The created block
        """
        block = Block(x, y, width, height, material)
        self.blocks.append(block)
        return block
    
    def add_blocks_from_layout(self, layout):
        """
        Add multiple blocks from a layout definition.
        
        Args:
            layout (list): List of dictionaries containing block definitions:
                          [{'x': 100, 'y': 200, 'width': 50, 'height': 50, 'material': 'wood'}, ...]
        """
        material_map = {
            'wood': BlockMaterial.WOOD,
            'ice': BlockMaterial.ICE,
            'stone': BlockMaterial.STONE
        }
        
        for block_def in layout:
            material = material_map.get(block_def.get('material', 'wood'), BlockMaterial.WOOD)
            self.add_block(
                block_def['x'],
                block_def['y'],
                block_def['width'],
                block_def['height'],
                material
            )
    
    def create_structure_tower(self, base_x, base_y, block_width, block_height, 
                                 num_layers, material=BlockMaterial.WOOD):
        """
        Create a tower structure.
        
        Args:
            base_x (float): Base X position
            base_y (float): Base Y position (bottom of tower)
            block_width (float): Width of each block
            block_height (float): Height of each block
            num_layers (int): Number of layers in the tower
            material (BlockMaterial): Block material
        
        Returns:
            list: List of created blocks
        """
        created_blocks = []
        
        for layer in range(num_layers):
            y = base_y - (layer + 1) * block_height
            block = self.add_block(
                base_x - block_width / 2,
                y,
                block_width,
                block_height,
                material
            )
            created_blocks.append(block)
        
        return created_blocks
    
    def create_structure_wall(self, start_x, base_y, block_width, block_height,
                                num_blocks, material=BlockMaterial.WOOD):
        """
        Create a horizontal wall structure.
        
        Args:
            start_x (float): Starting X position
            base_y (float): Base Y position (bottom of wall)
            block_width (float): Width of each block
            block_height (float): Height of each block
            num_blocks (int): Number of blocks in the wall
            material (BlockMaterial): Block material
        
        Returns:
            list: List of created blocks
        """
        created_blocks = []
        y = base_y - block_height
        
        for i in range(num_blocks):
            x = start_x + i * block_width
            block = self.add_block(x, y, block_width, block_height, material)
            created_blocks.append(block)
        
        return created_blocks
    
    def create_structure_pyramid(self, base_x, base_y, block_width, block_height,
                                   num_layers, material=BlockMaterial.WOOD):
        """
        Create a pyramid structure.
        
        Args:
            base_x (float): Center X position of base
            base_y (float): Base Y position (bottom of pyramid)
            block_width (float): Width of each block
            block_height (float): Height of each block
            num_layers (int): Number of layers in the pyramid
            material (BlockMaterial): Block material
        
        Returns:
            list: List of created blocks
        """
        created_blocks = []
        
        for layer in range(num_layers):
            blocks_in_layer = num_layers - layer
            layer_y = base_y - (layer + 1) * block_height
            layer_start_x = base_x - (blocks_in_layer * block_width) / 2
            
            for i in range(blocks_in_layer):
                x = layer_start_x + i * block_width
                block = self.add_block(x, layer_y, block_width, block_height, material)
                created_blocks.append(block)
        
        return created_blocks
    
    def get_alive_blocks(self):
        """
        Get all alive blocks.
        
        Returns:
            list: List of alive Block objects
        """
        return [block for block in self.blocks if block.is_alive]
    
    def get_destroyed_blocks(self):
        """
        Get all destroyed blocks.
        
        Returns:
            list: List of destroyed Block objects
        """
        return [block for block in self.blocks if not block.is_alive]
    
    def update(self):
        """
        Update all blocks (remove destroyed blocks if needed).
        """
        pass
    
    def draw(self, surface, camera_offset=(0, 0)):
        """
        Draw all alive blocks.
        
        Args:
            surface: Pygame surface to draw on
            camera_offset: Camera offset (x, y)
        """
        for block in self.blocks:
            if block.is_alive:
                block.draw(surface, camera_offset)
    
    def reset(self):
        """
        Reset all blocks to initial state.
        """
        for block in self.blocks:
            block.reset()
    
    def clear(self):
        """
        Remove all blocks.
        """
        self.blocks = []
    
    def get_blocks_count(self):
        """
        Get the count of alive and total blocks.
        
        Returns:
            dict: Dictionary with 'alive' and 'total' counts
        """
        return {
            'alive': len(self.get_alive_blocks()),
            'total': len(self.blocks)
        }
    
    def apply_explosion(self, explosion_x, explosion_y, explosion_radius, damage):
        """
        Apply explosion damage to all blocks in range.
        
        Args:
            explosion_x (float): X position of explosion center
            explosion_y (float): Y position of explosion center
            explosion_radius (float): Radius of explosion
            damage (float): Base damage at explosion center
        
        Returns:
            int: Number of blocks destroyed by the explosion
        """
        destroyed_count = 0
        
        for block in self.get_alive_blocks():
            if block.take_explosion_damage(explosion_x, explosion_y, explosion_radius, damage):
                destroyed_count += 1
        
        return destroyed_count
