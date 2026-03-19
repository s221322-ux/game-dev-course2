import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (128, 128, 128)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 100, 255)
YELLOW = (255, 255, 0)

# Paddle settings
PADDLE_WIDTH = 15
PADDLE_HEIGHT = 100
PADDLE_SPEED = 7

# Ball settings
BALL_SIZE = 15
BALL_SPEED_X = 5
BALL_SPEED_Y = 5
BALL_SPEED_INCREASE = 0.2

# Game settings
WINNING_SCORE = 5

class Paddle:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, PADDLE_WIDTH, PADDLE_HEIGHT)
        self.speed = PADDLE_SPEED
        self.score = 0
        
    def move_up(self):
        if self.rect.top > 0:
            self.rect.y -= self.speed
            
    def move_down(self):
        if self.rect.bottom < SCREEN_HEIGHT:
            self.rect.y += self.speed
            
    def ai_move(self, ball):
        # Simple AI: move towards the ball's y position
        if ball.rect.centery < self.rect.centery and self.rect.top > 0:
            self.rect.y -= self.speed
        elif ball.rect.centery > self.rect.centery and self.rect.bottom < SCREEN_HEIGHT:
            self.rect.y += self.speed
            
    def draw(self, screen):
        pygame.draw.rect(screen, WHITE, self.rect)
        pygame.draw.rect(screen, GRAY, self.rect, 3)  # Border

class Ball:
    def __init__(self):
        self.reset()
        
    def reset(self):
        self.rect = pygame.Rect(SCREEN_WIDTH // 2 - BALL_SIZE // 2,
                               SCREEN_HEIGHT // 2 - BALL_SIZE // 2,
                               BALL_SIZE, BALL_SIZE)
        self.speed_x = BALL_SPEED_X * random.choice([-1, 1])
        self.speed_y = BALL_SPEED_Y * random.choice([-1, 1])
        
    def move(self):
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y
        
        # Bounce off top and bottom
        if self.rect.top <= 0 or self.rect.bottom >= SCREEN_HEIGHT:
            self.speed_y *= -1
            
    def draw(self, screen):
        pygame.draw.rect(screen, YELLOW, self.rect)
        pygame.draw.rect(screen, WHITE, self.rect, 2)

class Button:
    def __init__(self, x, y, width, height, text, color, hover_color):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.current_color = color
        self.font = pygame.font.Font(None, 36)
        
    def draw(self, screen):
        pygame.draw.rect(screen, self.current_color, self.rect)
        pygame.draw.rect(screen, WHITE, self.rect, 3)
        
        text_surface = self.font.render(self.text, True, WHITE)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)
        
    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            if self.rect.collidepoint(event.pos):
                self.current_color = self.hover_color
            else:
                self.current_color = self.color
                
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                return True
        return False

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("AI Pong")
        self.clock = pygame.time.Clock()
        self.font_large = pygame.font.Font(None, 74)
        self.font_medium = pygame.font.Font(None, 48)
        self.font_small = pygame.font.Font(None, 36)
        
        # Game objects
        self.player = Paddle(30, SCREEN_HEIGHT // 2 - PADDLE_HEIGHT // 2)
        self.ai = Paddle(SCREEN_WIDTH - 30 - PADDLE_WIDTH, 
                        SCREEN_HEIGHT // 2 - PADDLE_HEIGHT // 2)
        self.ball = Ball()
        
        # Game state
        self.game_state = "menu"  # menu, playing, game_over
        self.winner = None
        
        # Buttons
        button_width = 200
        button_height = 50
        self.start_button = Button(SCREEN_WIDTH // 2 - button_width // 2,
                                   SCREEN_HEIGHT // 2 + 50,
                                   button_width, button_height,
                                   "Start Game", BLUE, GREEN)
        self.play_again_button = Button(SCREEN_WIDTH // 2 - button_width // 2,
                                        SCREEN_HEIGHT // 2 + 100,
                                        button_width, button_height,
                                        "Play Again", BLUE, GREEN)
        self.menu_button = Button(SCREEN_WIDTH // 2 - button_width // 2,
                                  SCREEN_HEIGHT // 2 + 160,
                                  button_width, button_height,
                                  "Main Menu", BLUE, GREEN)
        
    def reset_game(self):
        self.player = Paddle(30, SCREEN_HEIGHT // 2 - PADDLE_HEIGHT // 2)
        self.ai = Paddle(SCREEN_WIDTH - 30 - PADDLE_WIDTH, 
                        SCREEN_HEIGHT // 2 - PADDLE_HEIGHT // 2)
        self.ball = Ball()
        self.player.score = 0
        self.ai.score = 0
        
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
                
            if self.game_state == "menu":
                if self.start_button.handle_event(event):
                    self.game_state = "playing"
                    self.reset_game()
                    
            elif self.game_state == "game_over":
                if self.play_again_button.handle_event(event):
                    self.game_state = "playing"
                    self.reset_game()
                if self.menu_button.handle_event(event):
                    self.game_state = "menu"
                    
        return True
        
    def update(self):
        if self.game_state != "playing":
            return
            
        # Player controls
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            self.player.move_up()
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            self.player.move_down()
            
        # AI move
        self.ai.ai_move(self.ball)
        
        # Ball movement
        self.ball.move()
        
        # Ball collision with paddles
        if self.ball.rect.colliderect(self.player.rect):
            self.ball.speed_x = abs(self.ball.speed_x) + BALL_SPEED_INCREASE
            # Add some angle based on where it hits the paddle
            relative_intersect_y = (self.player.rect.centery - self.ball.rect.centery)
            normalized_intersect = relative_intersect_y / (PADDLE_HEIGHT / 2)
            self.ball.speed_y = -normalized_intersect * abs(self.ball.speed_x)
            
        if self.ball.rect.colliderect(self.ai.rect):
            self.ball.speed_x = -abs(self.ball.speed_x) - BALL_SPEED_INCREASE
            relative_intersect_y = (self.ai.rect.centery - self.ball.rect.centery)
            normalized_intersect = relative_intersect_y / (PADDLE_HEIGHT / 2)
            self.ball.speed_y = -normalized_intersect * abs(self.ball.speed_x)
            
        # Score points
        if self.ball.rect.left <= 0:
            self.ai.score += 1
            self.ball.reset()
            if self.ai.score >= WINNING_SCORE:
                self.winner = "AI"
                self.game_state = "game_over"
                
        if self.ball.rect.right >= SCREEN_WIDTH:
            self.player.score += 1
            self.ball.reset()
            if self.player.score >= WINNING_SCORE:
                self.winner = "Player"
                self.game_state = "game_over"
                
    def draw_menu(self):
        self.screen.fill(BLACK)
        
        # Title
        title_text = self.font_large.render("AI PONG", True, WHITE)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 150))
        self.screen.blit(title_text, title_rect)
        
        # Instructions
        inst1 = self.font_small.render("Player 1: W/S or Up/Down arrows", True, GRAY)
        inst2 = self.font_small.render("First to 5 points wins", True, GRAY)
        inst1_rect = inst1.get_rect(center=(SCREEN_WIDTH // 2, 250))
        inst2_rect = inst2.get_rect(center=(SCREEN_WIDTH // 2, 300))
        self.screen.blit(inst1, inst1_rect)
        self.screen.blit(inst2, inst2_rect)
        
        # Start button
        self.start_button.draw(self.screen)
        
    def draw_game(self):
        self.screen.fill(BLACK)
        
        # Draw center line
        for i in range(0, SCREEN_HEIGHT, 30):
            pygame.draw.rect(self.screen, GRAY, 
                           (SCREEN_WIDTH // 2 - 2, i, 4, 15))
        
        # Draw paddles and ball
        self.player.draw(self.screen)
        self.ai.draw(self.screen)
        self.ball.draw(self.screen)
        
        # Draw scores
        player_score_text = self.font_large.render(str(self.player.score), True, WHITE)
        ai_score_text = self.font_large.render(str(self.ai.score), True, WHITE)
        self.screen.blit(player_score_text, (SCREEN_WIDTH // 4, 50))
        self.screen.blit(ai_score_text, (3 * SCREEN_WIDTH // 4, 50))
        
        # Draw win target
        target_text = self.font_small.render(f"First to {WINNING_SCORE}", True, GRAY)
        target_rect = target_text.get_rect(center=(SCREEN_WIDTH // 2, 30))
        self.screen.blit(target_text, target_rect)
        
    def draw_game_over(self):
        self.screen.fill(BLACK)
        
        # Winner text
        if self.winner == "Player":
            winner_text = self.font_large.render("YOU WIN!", True, GREEN)
        else:
            winner_text = self.font_large.render("AI WINS!", True, RED)
            
        winner_rect = winner_text.get_rect(center=(SCREEN_WIDTH // 2, 200))
        self.screen.blit(winner_text, winner_rect)
        
        # Final score
        score_text = self.font_medium.render(f"{self.player.score} - {self.ai.score}", 
                                            True, WHITE)
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, 300))
        self.screen.blit(score_text, score_rect)
        
        # Buttons
        self.play_again_button.draw(self.screen)
        self.menu_button.draw(self.screen)
        
    def run(self):
        running = True
        while running:
            running = self.handle_events()
            self.update()
            
            # Draw based on game state
            if self.game_state == "menu":
                self.draw_menu()
            elif self.game_state == "playing":
                self.draw_game()
            elif self.game_state == "game_over":
                self.draw_game_over()
                
            pygame.display.flip()
            self.clock.tick(FPS)
            
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = Game()
    game.run()