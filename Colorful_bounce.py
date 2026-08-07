import pygame
import random

# initialize Pygame
pygame.init()

# custon event IDs for color change events
SPRITE_COLOR_CHANGE_EVENT = pygame.USEREVENT + 1
BACKGROUND_COLOR_CHANGE_EVENT = pygame.USEREVENT + 2

# define basic color using pygame.color
# background color
BLUE = pygame.Color('blue')
LIGHTBLUE = pygame.Color('lightblue')
DARKBLUE = pygame.Color('darkblue')

# sprite colors
YELLOW = pygame.Color('yellow')
MAGENTA = pygame.Color('magenta')
ORANGE = pygame.Color('orange')
WHITE = pygame.Color('white')

# sprite class representing the moving object
class Sprite(pygame.sprite.Sprite):
    # constructormeathed
    def __init__(self, color, height,width):
        # call to parent class constroctor
        super().__init__()
        # create the sprite's surface with dimensions and color
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.velocity = [random.choice([-1, 1]), random.choice([-1, 1])]
    def update(self):
        # move the sprite by its velosity
        self.rect.move_ip(self.velocity)
        # Falg to track if the sprite hits a boundary
        boundary_hit = False
        # check for collisions with left or right boundaries and reverse directions
        if self.rect.left <= 0 or self.rect.right >= 500:
            self.velocity[0] = -self.velocity[0]
            boundary_hit = True

        # check for collisions with top or bottom boundaries and reverse directions
        if self.rect.top <= 0 or self.rect.bottom >=400:
            self.velocity[1] = -self.velocity[1]
            boundary_hit = True

        # if a boundary was hit, post event to change colors
        if boundary_hit:
            pygame.event.post(pygame.event.Event(SPRITE_COLOR_CHANGE_EVENT))
            pygame.event.post(pygame.event.Event(BACKGROUND_COLOR_CHANGE_EVENT))
            
            
    # meathod to change the SPrite's color
    def change_color(self):
        self.image.fill(random.choice([YELLOW, MAGENTA, ORANGE, WHITE]))

# function to change the background color
def change_background_color():
    global bg_color
    bg_color = random.choice([BLUE, LIGHTBLUE, DARKBLUE])


# create a group to hold the sprite
all_sprites_list = pygame.sprite.Group()
# instantitate the sprite
spl = Sprite(WHITE, 20, 30)
# randomlu position the sprite
spl.rect.x = random.randint(0, 480)
spl.rect.y = random.randint(0, 370)
# add the sprite to the group
all_sprites_list.add(spl)
# Create the game
screen = pygame.display.set_mode((500, 400))
# set the window title
pygame.display.set_caption("Boundary Sprite")
# Set the initial background color
bg_color = BLUE
# apply the background color
screen.fill(bg_color)

# game loop control flag
exit = False
# create a clock object to control frame rate
clock = pygame.time.Clock()

# Main game loop
while not exit:
    # Event handling loop
    for event in pygame.event.get():
        # if the window's close button is clicked, exit the game
        if event.type == pygame.QUIT:
            exit = True
        # if the sprite color change event is triggered, change the sprite's color
        elif event.type == SPRITE_COLOR_CHANGE_EVENT:
            spl.change_color()
        # if the background color change event is triggered, change the background color
        elif event.type == BACKGROUND_COLOR_CHANGE_EVENT:
            change_background_color()
    # update all sprites 
    all_sprites_list.update()
    # fill the screen with the currect background color
    screen.fill(bg_color)
    # Draw all sprites to the scrreen
    all_sprites_list.draw(screen)
    
    # refresh the display
    pygame.display.flip()
    #limit the frame rate to 240 fps
    clock.tick(1)
    
# uninitalize all pygame modules and close the window 
pygame.quit()
    
