import pygame
import random
import sys
import os

# Initialize Pygame
pygame.init()
pygame.mixer.init()  # Initialize mixer for sounds

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (34, 139, 34)  # Dark green for road
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
GRAY = (128, 128, 128)
DARK_GRAY = (64, 64, 64)

# Car class
=======
LIGHT_BLUE = (173, 216, 230)
BRIGHT_WHITE = (255, 255, 200)  # For high beam lights
DIM_WHITE = (200, 200, 150)     # For low beam lights

# Car class
=======

# Car class
class Car(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((50, 100), pygame.SRCALPHA)
        self.draw_car()
        self.rect = self.image.get_rect()
        self.rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT - 100)
        self.speed = 5

    def draw_car(self):
        # Car body (gradient)
        pygame.draw.rect(self.image, RED, (5, 30, 40, 50))
        pygame.draw.rect(self.image, (200, 0, 0), (10, 35, 30, 40))

        # Car roof
        pygame.draw.rect(self.image, DARK_GRAY, (15, 15, 20, 25))

        # Wheels
        pygame.draw.circle(self.image, BLACK, (15, 75), 8)
        pygame.draw.circle(self.image, BLACK, (35, 75), 8)
        pygame.draw.circle(self.image, GRAY, (15, 75), 5)
        pygame.draw.circle(self.image, GRAY, (35, 75), 5)

        # Headlights
        pygame.draw.circle(self.image, YELLOW, (45, 45), 3)
        pygame.draw.circle(self.image, YELLOW, (45, 55), 3)

        # Windows
        pygame.draw.rect(self.image, LIGHT_BLUE, (18, 18, 14, 20))

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] and self.rect.right < SCREEN_WIDTH:
            self.rect.x += self.speed

# Obstacle class
class Obstacle(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((50, 50), pygame.SRCALPHA)
        self.draw_obstacle()
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, SCREEN_WIDTH - 50)
        self.rect.y = -50
        self.speed = 3

    def draw_obstacle(self):
        # Draw a more detailed obstacle (like a barrel or cone)
        pygame.draw.polygon(self.image, BLUE, [(25, 5), (45, 25), (25, 45), (5, 25)])
        pygame.draw.polygon(self.image, DARK_GRAY, [(25, 10), (40, 25), (25, 40), (10, 25)])
        # Add some highlights
        pygame.draw.polygon(self.image, LIGHT_BLUE, [(25, 8), (35, 20), (25, 32), (15, 20)])

    def update(self):
        self.rect.y += self.speed
        if self.rect.top > SCREEN_HEIGHT:
            self.kill()

# Main game function
def main():
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Supercar 2.0")
    clock = pygame.time.Clock()

    # Sprite groups
    all_sprites = pygame.sprite.Group()
    obstacles = pygame.sprite.Group()

    # Create player car
    player = Car()
    all_sprites.add(player)

    # Game variables
    score = 0
    font = pygame.font.Font(None, 36)

    # Simulator variables
    speed = 0
    gear = 1
    lights_on = False
    high_beam = False
    horn_sound = None  # Will load if available

    # Try to load horn sound
    try:
        horn_sound = pygame.mixer.Sound("horn.wav")  # Assume sound file exists
    except:
        horn_sound = None

    # Obstacle spawn timer
    obstacle_timer = 0

    running = True
    while running:
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_h:  # Horn
                    if horn_sound:
                        horn_sound.play()
                elif event.key == pygame.K_l:  # Toggle lights
                    lights_on = not lights_on
                elif event.key == pygame.K_b:  # Toggle high/low beam
                    if lights_on:
                        high_beam = not high_beam
                elif event.key == pygame.K_UP:  # Accelerate
                    speed = min(speed + 1, 200)
                elif event.key == pygame.K_DOWN:  # Brake
                    speed = max(speed - 2, 0)
                elif event.key == pygame.K_g:  # Shift gear
                    gear = (gear % 5) + 1

        # Spawn obstacles
        obstacle_timer += 1
        if obstacle_timer > 120:  # Spawn every 2 seconds at 60 FPS
            obstacle = Obstacle()
            all_sprites.add(obstacle)
            obstacles.add(obstacle)
            obstacle_timer = 0

        # Update sprites
        all_sprites.update()

        # Check collisions
        if pygame.sprite.spritecollide(player, obstacles, False):
            running = False

        # Draw everything
        # Sky background
        screen.fill(LIGHT_BLUE)

        # Grass on sides
        pygame.draw.rect(screen, GREEN, (0, 0, SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT))
        pygame.draw.rect(screen, GREEN, (SCREEN_WIDTH // 2 + 100, 0, SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT))

        # Road
        pygame.draw.rect(screen, GRAY, (SCREEN_WIDTH // 2 - 100, 0, 200, SCREEN_HEIGHT))

        # Road edges
        pygame.draw.line(screen, YELLOW, (SCREEN_WIDTH // 2 - 100, 0), (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT), 5)
        pygame.draw.line(screen, YELLOW, (SCREEN_WIDTH // 2 + 100, 0), (SCREEN_WIDTH // 2 + 100, SCREEN_HEIGHT), 5)

        # Dashed center lines
        for y in range(0, SCREEN_HEIGHT, 40):
            pygame.draw.line(screen, WHITE, (SCREEN_WIDTH // 2 - 2, y), (SCREEN_WIDTH // 2 - 2, y + 20), 4)
            pygame.draw.line(screen, WHITE, (SCREEN_WIDTH // 2 + 2, y), (SCREEN_WIDTH // 2 + 2, y + 20), 4)

        all_sprites.draw(screen)

        # Draw score
        score_text = font.render(f"Score: {score}", True, BLACK)
        screen.blit(score_text, (10, 10))

        pygame.display.flip()

        # Increase score
        score += 1

    # Game over screen
    screen.fill(BLACK)
    game_over_text = font.render("Game Over!", True, WHITE)
    final_score_text = font.render(f"Final Score: {score}", True, WHITE)
    screen.blit(game_over_text, (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 - 50))
    screen.blit(final_score_text, (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2))
    pygame.display.flip()

    # Wait for user to close
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                waiting = False

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
