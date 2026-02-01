import pygame
import random
import sys
import os

# ------------------- Initialization -------------------
pygame.init()

# Screen size dynamically
info = pygame.display.Info()
WIDTH, HEIGHT = info.current_w - 100, info.current_h - 150  # screen minus margin
BLOCK = 20  # snake block size

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
RED = (220, 0, 0)
YELLOW = (255, 215, 0)
CYAN = (0, 255, 200)

# Set screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🐍 Snake Game (Pygame)")
clock = pygame.time.Clock()

font = pygame.font.SysFont("consolas", 30)

# ------------------- High Score -------------------
HS_FILE = "highscore.txt"
if os.path.exists(HS_FILE):
    with open(HS_FILE, "r") as f:
        try:
            high_score = int(f.read())
        except:
            high_score = 0
else:
    high_score = 0

# ------------------- Helper Functions -------------------
def draw_text(text, color, x, y):
    message = font.render(text, True, color)
    screen.blit(message, [x, y])

def snake_draw(snake_body):
    for x, y in snake_body:
        pygame.draw.rect(screen, GREEN, [x, y, BLOCK, BLOCK])
        pygame.draw.rect(screen, BLACK, [x, y, BLOCK, BLOCK], 2)

def random_food():
    x = random.randrange(0, WIDTH - BLOCK, BLOCK)
    y = random.randrange(50, HEIGHT - BLOCK, BLOCK)
    return x, y

def save_highscore(score):
    with open(HS_FILE, "w") as f:
        f.write(str(score))

# ------------------- Game Loop -------------------
def game_loop():
    global high_score

    x = WIDTH // 2
    y = HEIGHT // 2

    x_change = 0
    y_change = 0

    snake_body = []
    snake_length = 1

    food_x, food_y = random_food()
    score = 0
    speed = 10  # initial FPS (slow)

    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                save_highscore(high_score)
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and x_change == 0:
                    x_change = -BLOCK
                    y_change = 0
                elif event.key == pygame.K_RIGHT and x_change == 0:
                    x_change = BLOCK
                    y_change = 0
                elif event.key == pygame.K_UP and y_change == 0:
                    y_change = -BLOCK
                    x_change = 0
                elif event.key == pygame.K_DOWN and y_change == 0:
                    y_change = BLOCK
                    x_change = 0

        x += x_change
        y += y_change

        # Border collision
        if x < 0 or x >= WIDTH or y < 50 or y >= HEIGHT:
            running = False

        screen.fill(BLACK)

        # Header bar
        pygame.draw.rect(screen, CYAN, [0, 0, WIDTH, 50])
        draw_text(f"SCORE: {score}", YELLOW, 10, 10)
        draw_text(f"HIGH SCORE: {high_score}", YELLOW, WIDTH - 220, 10)

        # Draw food
        pygame.draw.rect(screen, RED, [food_x, food_y, BLOCK, BLOCK])

        # Update snake
        snake_body.append([x, y])
        if len(snake_body) > snake_length:
            del snake_body[0]

        # Self collision
        for block in snake_body[:-1]:
            if block == [x, y]:
                running = False

        snake_draw(snake_body)

        # Food eaten
        if x == food_x and y == food_y:
            food_x, food_y = random_food()
            snake_length += 1
            score += 10
            speed += 0.5  # slightly faster

        # Update high score
        if score > high_score:
            high_score = score

        pygame.display.update()
        clock.tick(speed)

    save_highscore(high_score)
    game_over_screen(score)

# ------------------- Game Over -------------------
def game_over_screen(score):
    while True:
        screen.fill(BLACK)
        draw_text("GAME OVER", RED, WIDTH//2 - 100, HEIGHT//2 - 50)
        draw_text(f"FINAL SCORE: {score}", YELLOW, WIDTH//2 - 120, HEIGHT//2)
        draw_text("Press ENTER to Play Again | ESC to Exit", WHITE, WIDTH//2 - 250, HEIGHT//2 + 50)
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    game_loop()
                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

# ------------------- Main -------------------
if __name__ == "__main__":
    game_loop()
