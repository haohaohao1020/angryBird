import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pygame
from .game_config import GameConfig
from .background import Background
from .level_loader import LevelLoader
from .game_state import GameState, GamePhase

from physics import PhysicsEngine, Boundary
from slingshot import Slingshot, InputHandler
from birds import BirdManager, BirdState
from blocks import BlockManager
from pigs import PigManager
from collision import CollisionManager

class GameScene:
    """
    Main game scene that manages all game systems and the game loop.
    """
    
    def __init__(self):
        """
        Initialize the game scene.
        """
        pygame.init()
        
        self.screen = pygame.display.set_mode(
            (GameConfig.SCREEN_WIDTH, GameConfig.SCREEN_HEIGHT)
        )
        pygame.display.set_caption("Angry Birds - Modular Architecture")
        
        self.clock = pygame.time.Clock()
        self.running = True
        
        self._init_systems()
        
        self.level_loader.load_level_to_managers(
            self.bird_manager,
            self.block_manager,
            self.pig_manager
        )
        
        self.font = pygame.font.Font(None, 36)
        self.large_font = pygame.font.Font(None, 72)
    
    def _init_systems(self):
        """
        Initialize all game systems.
        """
        self.physics_engine = PhysicsEngine()
        
        self.boundary = Boundary(
            GameConfig.SCREEN_WIDTH,
            GameConfig.SCREEN_HEIGHT,
            GameConfig.GROUND_HEIGHT
        )
        
        self.background = Background(
            GameConfig.SCREEN_WIDTH,
            GameConfig.SCREEN_HEIGHT,
            GameConfig.GROUND_HEIGHT
        )
        
        self.slingshot = Slingshot(
            GameConfig.SLINGSHOT_ANCHOR_X,
            GameConfig.SLINGSHOT_ANCHOR_Y
        )
        
        self.input_handler = InputHandler(self.slingshot)
        
        self.bird_manager = BirdManager(
            GameConfig.SLINGSHOT_ANCHOR_X,
            GameConfig.SLINGSHOT_ANCHOR_Y
        )
        
        self.block_manager = BlockManager()
        
        self.pig_manager = PigManager()
        
        self.collision_manager = CollisionManager(
            self.boundary.get_ground_y()
        )
        
        self.level_loader = LevelLoader()
        
        self.game_state = GameState()
        
        self.camera_x = 0
        self.camera_target_x = 0
    
    def handle_events(self):
        """
        Handle pygame events.
        """
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if self.game_state.is_idle() or self.game_state.is_aiming():
                        current_bird = self.bird_manager.current_bird
                        if current_bird:
                            mouse_pos = pygame.mouse.get_pos()
                            bird_screen_x = current_bird.x - self.camera_x
                            bird_screen_y = current_bird.y
                            
                            if abs(mouse_pos[0] - bird_screen_x) < current_bird.radius * 2 and \
                               abs(mouse_pos[1] - bird_screen_y) < current_bird.radius * 2:
                                self.slingshot.bird_position = (current_bird.x, current_bird.y)
                                self.slingshot.is_being_dragged = True
                                self.slingshot.is_launched = False
                                self.game_state.set_phase(GamePhase.AIMING)
                                current_bird.state = BirdState.DRAGGING
            
            elif event.type == pygame.MOUSEMOTION:
                if self.game_state.is_aiming():
                    mouse_pos = pygame.mouse.get_pos()
                    world_x = mouse_pos[0] + self.camera_x
                    world_y = mouse_pos[1]
                    
                    clamped_pos = self.slingshot.force_mapper.clamp_drag_point(
                        (self.slingshot.anchor_x, self.slingshot.anchor_y),
                        (world_x, world_y)
                    )
                    
                    self.slingshot.bird_position = clamped_pos
                    
                    current_bird = self.bird_manager.current_bird
                    if current_bird:
                        current_bird.x = clamped_pos[0]
                        current_bird.y = clamped_pos[1]
            
            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    if self.game_state.is_aiming():
                        velocity = self.slingshot.release()
                        
                        current_bird = self.bird_manager.current_bird
                        if current_bird and velocity:
                            current_bird.launch(velocity)
                            self.bird_manager.launched_birds.append(current_bird)
                            self.bird_manager.all_active_birds.append(current_bird)
                            self.bird_manager.current_bird = None
                            self.game_state.increment_birds_used()
                            self.game_state.set_phase(GamePhase.FLYING)
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if self.game_state.is_flying():
                        skill_activated = self.bird_manager.activate_current_bird_skill()
                
                elif event.key == pygame.K_r:
                    self._reset_level()
                
                elif event.key == pygame.K_ESCAPE:
                    if self.game_state.is_paused():
                        self.game_state.set_phase(GamePhase.IDLE)
                    else:
                        self.game_state.set_phase(GamePhase.PAUSED)
                
                elif event.key == pygame.K_n:
                    if self.game_state.is_level_complete():
                        self._next_level()
                
                elif event.key == pygame.K_LEFT:
                    self.camera_target_x = max(GameConfig.CAMERA_MIN_X, self.camera_target_x - 20)
                
                elif event.key == pygame.K_RIGHT:
                    self.camera_target_x = min(GameConfig.CAMERA_MAX_X, self.camera_target_x + 20)
    
    def update(self):
        """
        Update all game systems.
        """
        if self.game_state.is_paused():
            return
        
        self.background.update()
        
        self.camera_x += (self.camera_target_x - self.camera_x) * 0.1
        
        flying_birds = self.bird_manager.get_flying_birds()
        if flying_birds and self.game_state.is_flying():
            avg_x = sum(bird.x for bird in flying_birds) / len(flying_birds)
            target_camera = max(GameConfig.CAMERA_MIN_X, 
                                min(GameConfig.CAMERA_MAX_X, avg_x - GameConfig.SCREEN_WIDTH / 3))
            self.camera_target_x = target_camera
        
        self.bird_manager.update(self.physics_engine, self.boundary)
        
        collision_summary = self.collision_manager.update(
            self.bird_manager,
            self.block_manager,
            self.pig_manager
        )
        
        if collision_summary['pigs_killed'] > 0:
            self.game_state.increment_pigs_destroyed(collision_summary['pigs_killed'])
        
        if collision_summary['blocks_destroyed'] > 0:
            self.game_state.increment_blocks_destroyed(collision_summary['blocks_destroyed'])
        
        if self.game_state.is_flying():
            if self.bird_manager.are_all_birds_settled():
                if self.pig_manager.all_pigs_dead():
                    self.game_state.set_phase(GamePhase.LEVEL_COMPLETE)
                elif self.bird_manager.are_all_birds_launched():
                    self.game_state.set_phase(GamePhase.LEVEL_FAILED)
                else:
                    self.game_state.set_phase(GamePhase.WAITING)
        
        elif self.game_state.is_waiting():
            if self.game_state.update_wait_timer():
                if self.pig_manager.all_pigs_dead():
                    self.game_state.set_phase(GamePhase.LEVEL_COMPLETE)
                else:
                    self.bird_manager.spawn_next_bird()
                    if self.bird_manager.current_bird:
                        self.slingshot.reset()
                        self.game_state.set_phase(GamePhase.IDLE)
                        self.camera_target_x = 0
                    else:
                        self.game_state.set_phase(GamePhase.LEVEL_FAILED)
    
    def draw(self):
        """
        Draw all game elements.
        """
        self.screen.fill(GameConfig.SKY_COLOR)
        
        self.background.draw(self.screen, (self.camera_x, 0))
        
        self.slingshot.draw(self.screen)
        
        self.block_manager.draw(self.screen, (self.camera_x, 0))
        
        self.pig_manager.draw(self.screen, (self.camera_x, 0))
        
        self.bird_manager.draw(self.screen, (self.camera_x, 0))
        
        self._draw_ui()
        
        pygame.display.flip()
    
    def _draw_ui(self):
        """
        Draw the user interface.
        """
        score_text = self.font.render(f"Score: {self.game_state.get_score()}", True, (0, 0, 0))
        self.screen.blit(score_text, (10, 10))
        
        level_text = self.font.render(
            f"Level: {self.level_loader.current_level}",
            True, (0, 0, 0)
        )
        self.screen.blit(level_text, (10, 50))
        
        pigs_count = self.pig_manager.get_pigs_count()
        pigs_text = self.font.render(
            f"Pigs: {pigs_count['alive']}/{pigs_count['total']}",
            True, (0, 0, 0)
        )
        self.screen.blit(pigs_text, (10, 90))
        
        birds_remaining = len(self.bird_manager.bird_queue)
        if self.bird_manager.current_bird:
            birds_remaining += 1
        birds_text = self.font.render(
            f"Birds: {birds_remaining}",
            True, (0, 0, 0)
        )
        self.screen.blit(birds_text, (10, 130))
        
        if self.game_state.is_aiming():
            power = self.slingshot.get_launch_power()
            power_bar_width = 200
            power_bar_height = 20
            power_bar_x = GameConfig.SCREEN_WIDTH - power_bar_width - 20
            power_bar_y = 20
            
            pygame.draw.rect(
                self.screen,
                (50, 50, 50),
                (power_bar_x, power_bar_y, power_bar_width, power_bar_height),
                2
            )
            
            fill_width = int(power * power_bar_width)
            if power < 0.5:
                color = (0, 255, 0)
            elif power < 0.8:
                color = (255, 255, 0)
            else:
                color = (255, 0, 0)
            
            pygame.draw.rect(
                self.screen,
                color,
                (power_bar_x, power_bar_y, fill_width, power_bar_height)
            )
            
            power_text = self.font.render(f"Power: {int(power * 100)}%", True, (0, 0, 0))
            self.screen.blit(power_text, (power_bar_x, power_bar_y - 30))
        
        if self.game_state.is_level_complete():
            overlay = pygame.Surface(
                (GameConfig.SCREEN_WIDTH, GameConfig.SCREEN_HEIGHT),
                pygame.SRCALPHA
            )
            overlay.fill((0, 0, 0, 128))
            self.screen.blit(overlay, (0, 0))
            
            win_text = self.large_font.render("LEVEL COMPLETE!", True, (0, 255, 0))
            win_rect = win_text.get_rect(center=(
                GameConfig.SCREEN_WIDTH // 2,
                GameConfig.SCREEN_HEIGHT // 2 - 50
            ))
            self.screen.blit(win_text, win_rect)
            
            score_text = self.large_font.render(
                f"Score: {self.game_state.get_score()}",
                True, (255, 255, 255)
            )
            score_rect = score_text.get_rect(center=(
                GameConfig.SCREEN_WIDTH // 2,
                GameConfig.SCREEN_HEIGHT // 2 + 20
            ))
            self.screen.blit(score_text, score_rect)
            
            if self.level_loader.has_next_level():
                next_text = self.font.render("Press 'N' for Next Level", True, (255, 255, 255))
            else:
                next_text = self.font.render("Congratulations! You Win!", True, (255, 255, 255))
            next_rect = next_text.get_rect(center=(
                GameConfig.SCREEN_WIDTH // 2,
                GameConfig.SCREEN_HEIGHT // 2 + 80
            ))
            self.screen.blit(next_text, next_rect)
        
        if self.game_state.is_level_failed():
            overlay = pygame.Surface(
                (GameConfig.SCREEN_WIDTH, GameConfig.SCREEN_HEIGHT),
                pygame.SRCALPHA
            )
            overlay.fill((0, 0, 0, 128))
            self.screen.blit(overlay, (0, 0))
            
            fail_text = self.large_font.render("LEVEL FAILED!", True, (255, 0, 0))
            fail_rect = fail_text.get_rect(center=(
                GameConfig.SCREEN_WIDTH // 2,
                GameConfig.SCREEN_HEIGHT // 2 - 50
            ))
            self.screen.blit(fail_text, fail_rect)
            
            retry_text = self.font.render("Press 'R' to Retry", True, (255, 255, 255))
            retry_rect = retry_text.get_rect(center=(
                GameConfig.SCREEN_WIDTH // 2,
                GameConfig.SCREEN_HEIGHT // 2 + 20
            ))
            self.screen.blit(retry_text, retry_rect)
        
        if self.game_state.is_paused():
            overlay = pygame.Surface(
                (GameConfig.SCREEN_WIDTH, GameConfig.SCREEN_HEIGHT),
                pygame.SRCALPHA
            )
            overlay.fill((0, 0, 0, 128))
            self.screen.blit(overlay, (0, 0))
            
            pause_text = self.large_font.render("PAUSED", True, (255, 255, 255))
            pause_rect = pause_text.get_rect(center=(
                GameConfig.SCREEN_WIDTH // 2,
                GameConfig.SCREEN_HEIGHT // 2
            ))
            self.screen.blit(pause_text, pause_rect)
            
            resume_text = self.font.render("Press ESC to Resume", True, (255, 255, 255))
            resume_rect = resume_text.get_rect(center=(
                GameConfig.SCREEN_WIDTH // 2,
                GameConfig.SCREEN_HEIGHT // 2 + 50
            ))
            self.screen.blit(resume_text, resume_rect)
        
        help_text = self.font.render(
            "Drag bird to aim | Release to launch | Space: Skill | R: Reset | ESC: Pause",
            True, (50, 50, 50)
        )
        help_rect = help_text.get_rect(center=(
            GameConfig.SCREEN_WIDTH // 2,
            GameConfig.SCREEN_HEIGHT - 30
        ))
        self.screen.blit(help_text, help_rect)
    
    def _reset_level(self):
        """
        Reset the current level.
        """
        self.bird_manager.reset()
        self.block_manager.reset()
        self.pig_manager.reset()
        self.slingshot.reset()
        self.game_state.reset()
        self.camera_x = 0
        self.camera_target_x = 0
        
        self.level_loader.load_level_to_managers(
            self.bird_manager,
            self.block_manager,
            self.pig_manager
        )
    
    def _next_level(self):
        """
        Move to the next level.
        """
        if self.level_loader.next_level():
            self._reset_level()
    
    def run(self):
        """
        Run the main game loop.
        """
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(GameConfig.FPS)
        
        pygame.quit()
        sys.exit()
