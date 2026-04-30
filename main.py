"""
Angry Birds - Modular Architecture
A Python Pygame implementation with 7 independent systems.

Controls:
- Drag bird to aim
- Release to launch
- Space: Activate bird skill (when flying)
- R: Reset level
- ESC: Pause/Resume
- N: Next level (when level complete)
- Arrow keys: Move camera
"""

import sys
import os

def check_dependencies():
    """
    Check if required dependencies are installed.
    """
    try:
        import pygame
        return True
    except ImportError:
        print("Error: pygame is not installed.")
        print("Please install pygame by running:")
        print("  pip install pygame")
        return False

def main():
    """
    Main entry point for the game.
    """
    if not check_dependencies():
        sys.exit(1)
    
    from scene import GameScene
    
    print("=" * 50)
    print("  Angry Birds - Modular Architecture")
    print("=" * 50)
    print()
    print("Controls:")
    print("  - Drag bird to aim")
    print("  - Release to launch")
    print("  - Space: Activate bird skill (when flying)")
    print("  - R: Reset level")
    print("  - ESC: Pause/Resume")
    print("  - N: Next level (when level complete)")
    print("  - Arrow keys: Move camera")
    print()
    print("Bird Types:")
    print("  - Red: Basic bird (no skill)")
    print("  - Blue: Splits into 3 smaller birds")
    print("  - Yellow: Accelerates forward")
    print("  - Black: Explodes on impact or skill activation")
    print()
    print("Starting game...")
    print("=" * 50)
    
    game = GameScene()
    game.run()

if __name__ == "__main__":
    main()
