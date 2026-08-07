import pygame

# Initialize Pygame
pygame.init()

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Add Sprites Project")

# Colors
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)


# Define the Sprite class
class Player(pygame.sprite.Sprite):
    def __init__(self, color, width, height, x, y):
        super().__init__()
        # Create the rectangular surface for the sprite
        self.image = pygame.Surface([width, height])
        self.image.fill(color)

        # Get the rectangle object that has the dimensions of the image
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def move(self, x_change, y_change):
        self.rect.x += x_change
        self.rect.y += y_change


# Create two sprites
# Sprite 1: Controllable (Blue)
player1 = Player(BLUE, 50, 50, 100, 100)
# Sprite 2: Static (Red)
player2 = Player(RED, 50, 50, 400, 300)

# Group the sprites for easy rendering
all_sprites = pygame.sprite.Group()
all_sprites.add(player1)
all_sprites.add(player2)

# Game Loop variables
running = True
clock = pygame.time.Clock()
speed = 5

while running:
    # 1. Event Handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 2. Controls for the Blue Sprite
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player1.move(-speed, 0)
    if keys[pygame.K_RIGHT]:
        player1.move(speed, 0)
    if keys[pygame.K_UP]:
        player1.move(0, -speed)
    if keys[pygame.K_DOWN]:
        player1.move(0, speed)

    # 3. Drawing
    screen.fill(WHITE)  # Clear screen
    all_sprites.draw(screen)  # Draw all sprites in the group

    pygame.display.flip()  # Update the display
    clock.tick(60)  # Limit to 60 frames per second

pygame.quit()
