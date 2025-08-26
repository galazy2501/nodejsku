import pygame
import sys
import random

# Initialize Pygame
pygame.init()
# pygame.mixer.init() # Initialize mixer for sounds

# Sound effects (placeholders, requires sound files)
# eat_sound = pygame.mixer.Sound("eat.wav")
# game_over_sound = pygame.mixer.Sound("game_over.wav")

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Modern Snake Game")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BACKGROUND_COLOR = (30, 30, 30) # A dark grey for a modern look

# Game clock
clock = pygame.time.Clock()
FPS = 15 # Snake game is better with a lower FPS for grid movement

# Grid
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

# Directions
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

class Snake:
    def __init__(self):
        self.body = [pygame.Rect(GRID_WIDTH // 2 * GRID_SIZE, GRID_HEIGHT // 2 * GRID_SIZE, GRID_SIZE, GRID_SIZE)]
        self.direction = random.choice([UP, DOWN, LEFT, RIGHT])
        self.grow_snake = False
        self.score = 0

    def move(self):
        head = self.body[0].copy()
        head.x += self.direction[0] * GRID_SIZE
        head.y += self.direction[1] * GRID_SIZE

        self.body.insert(0, head)

        if self.grow_snake:
            self.grow_snake = False
        else:
            self.body.pop()

    def grow(self):
        self.grow_snake = True

    def draw(self, surface):
        head_color = (0, 255, 0) # Bright green
        tail_color = (0, 100, 0) # Dark green

        for i, segment in enumerate(self.body):
            # Interpolate color
            ratio = i / len(self.body)
            color = (
                int(head_color[0] * (1 - ratio) + tail_color[0] * ratio),
                int(head_color[1] * (1 - ratio) + tail_color[1] * ratio),
                int(head_color[2] * (1 - ratio) + tail_color[2] * ratio)
            )
            pygame.draw.rect(surface, color, segment, border_radius=5)

    def handle_input(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and self.direction != DOWN:
                self.direction = UP
            elif event.key == pygame.K_DOWN and self.direction != UP:
                self.direction = DOWN
            elif event.key == pygame.K_LEFT and self.direction != RIGHT:
                self.direction = LEFT
            elif event.key == pygame.K_RIGHT and self.direction != LEFT:
                self.direction = RIGHT

    def check_collision(self):
        head = self.body[0]
        # Wall collision
        if head.left < 0 or head.right > SCREEN_WIDTH or head.top < 0 or head.bottom > SCREEN_HEIGHT:
            return True
        # Self collision
        for segment in self.body[1:]:
            if head.colliderect(segment):
                return True
        return False

class Food:
    def __init__(self, snake_body):
        self.rect = self.randomize_position(snake_body)

    def randomize_position(self, snake_body):
        while True:
            x = random.randint(0, GRID_WIDTH - 1) * GRID_SIZE
            y = random.randint(0, GRID_HEIGHT - 1) * GRID_SIZE
            food_rect = pygame.Rect(x, y, GRID_SIZE, GRID_SIZE)
            if not any(segment.colliderect(food_rect) for segment in snake_body):
                return food_rect

    def draw(self, surface):
        pygame.draw.rect(surface, RED, self.rect, border_radius=5)


class Particle:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.vx = random.uniform(-2, 2)
        self.vy = random.uniform(-2, 2)
        self.size = random.randint(2, 5)
        self.color = random.choice([RED, (255, 165, 0), (255, 255, 0)]) # Red, Orange, Yellow
        self.life = 30 # half a second

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.life -= 1

    def draw(self, surface):
        if self.life > 0:
            # Simple circle for particle
            pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), self.size)

def game_over_screen(score, high_score):
    """Shows the game over screen and waits for player input."""
    game_over_font = pygame.font.Font(None, 75)
    prompt_font = pygame.font.Font(None, 30)

    game_over_text = game_over_font.render("Game Over", True, WHITE)
    score_text = prompt_font.render(f"Final Score: {score}", True, WHITE)
    high_score_text = prompt_font.render(f"High Score: {high_score}", True, WHITE)
    prompt_text = prompt_font.render("Press any key to play again", True, WHITE)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                return # Restart the game

        screen.fill(BACKGROUND_COLOR)
        screen.blit(game_over_text, (SCREEN_WIDTH // 2 - game_over_text.get_width() // 2, SCREEN_HEIGHT // 4))
        screen.blit(score_text, (SCREEN_WIDTH // 2 - score_text.get_width() // 2, SCREEN_HEIGHT // 2 - 20))
        screen.blit(high_score_text, (SCREEN_WIDTH // 2 - high_score_text.get_width() // 2, SCREEN_HEIGHT // 2 + 20))
        screen.blit(prompt_text, (SCREEN_WIDTH // 2 - prompt_text.get_width() // 2, SCREEN_HEIGHT * 3 // 4))
        pygame.display.flip()
        clock.tick(FPS)

def title_screen():
    """Shows the title screen and waits for player input."""
    title_font = pygame.font.Font(None, 100)
    prompt_font = pygame.font.Font(None, 30)

    title_text = title_font.render("Snake", True, WHITE)
    prompt_text = prompt_font.render("Press any key to start", True, WHITE)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                return

        screen.fill(BACKGROUND_COLOR)
        screen.blit(title_text, (SCREEN_WIDTH // 2 - title_text.get_width() // 2, SCREEN_HEIGHT // 3))
        screen.blit(prompt_text, (SCREEN_WIDTH // 2 - prompt_text.get_width() // 2, SCREEN_HEIGHT * 2 // 3))
        pygame.display.flip()
        clock.tick(FPS)

def main():
    """Main game loop."""
    try:
        with open("highscore.txt", "r") as f:
            high_score = int(f.read())
    except (FileNotFoundError, ValueError):
        high_score = 0

    title_screen()
    while True:
        score = game_loop()
        if score > high_score:
            high_score = score
            with open("highscore.txt", "w") as f:
                f.write(str(high_score))
        game_over_screen(score, high_score)

def game_loop():
    running = True
    snake = Snake()
    food = Food(snake.body)
    font = pygame.font.Font(None, 40)
    particles = []

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            snake.handle_input(event)

        snake.move()

        if snake.check_collision():
            # game_over_sound.play()
            return snake.score

        # Check for collision with food
        if snake.body[0].colliderect(food.rect):
            snake.grow()
            snake.score += 1
            # eat_sound.play()
            # Create particles
            for _ in range(20):
                particles.append(Particle(food.rect.centerx, food.rect.centery))
            food.rect = food.randomize_position(snake.body)

        # Update and draw particles
        for particle in particles[:]:
            particle.update()
            if particle.life <= 0:
                particles.remove(particle)

        # Drawing
        screen.fill(BACKGROUND_COLOR)
        snake.draw(screen)
        food.draw(screen)
        for particle in particles:
            particle.draw(screen)

        # Draw score
        score_text = font.render(f"Score: {snake.score}", True, WHITE)
        screen.blit(score_text, (10, 10))

        pygame.display.flip()

        # Cap the frame rate
        clock.tick(FPS)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
