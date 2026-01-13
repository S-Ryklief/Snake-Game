import pygame, sys , random 
# import pygame so it can be used 
# import sys so give access to system functionality
# import random module to generate random numbers

from pygame.math import Vector2 
# So that you don't have to type pygame.math whenver you use Vector2

class SNAKE:
    """Represents the snake in the game"""

    def __init__(self):
        self.body = [Vector2(5,10), Vector2(4,10), Vector2(3,10)]
        self.direction = Vector2(0,0)
        self.new_block = False

        # Imports snake head, tail and body images from the Graphics folder

        self.head_up = pygame.image.load('Graphics/head_up.png').convert_alpha()
        self.head_down = pygame.image.load('Graphics/head_down.png').convert_alpha()
        self.head_right = pygame.image.load('Graphics/head_right.png').convert_alpha()
        self.head_left = pygame.image.load('Graphics/head_left.png').convert_alpha()

        self.tail_up = pygame.image.load('Graphics/tail_up.png').convert_alpha()
        self.tail_down = pygame.image.load('Graphics/tail_down.png').convert_alpha()
        self.tail_right = pygame.image.load('Graphics/tail_right.png').convert_alpha()
        self.tail_left = pygame.image.load('Graphics/tail_left.png').convert_alpha()

        self.body_vertical = pygame.image.load('Graphics/body_vertical.png').convert_alpha()
        self.body_horizontal = pygame.image.load('Graphics/body_horizontal.png').convert_alpha()

        self.body_tr = pygame.image.load('Graphics/body_tr.png').convert_alpha()
        self.body_tl = pygame.image.load('Graphics/body_tl.png').convert_alpha()
        self.body_br = pygame.image.load('Graphics/body_br.png').convert_alpha()
        self.body_bl = pygame.image.load('Graphics/body_bl.png').convert_alpha()

        # Imports the sound file  from the Sound folder
        self.crunch_sound = pygame.mixer.Sound('Sound/crunch.wav')

    def draw_snake(self):
        """Draws the snake using images based on their position and direction"""

        # Update the images for the head and tail
        self.update_head_graphics()
        self.update_tail_graphics()

        for index,block in enumerate(self.body):
            x_pos = int(block.x * cell_size)
            y_pos = int(block.y * cell_size)
            block_rect = pygame.Rect(x_pos,y_pos,cell_size,cell_size)

            if index == 0:
                screen.blit(self.head,block_rect)
            elif index == len(self.body) -1:
                screen.blit(self.tail,block_rect)
            else:
                previous_block = self.body[index + 1] - block
                next_block = self.body[index - 1] - block
                if previous_block.x == next_block.x:
                    screen.blit(self.body_vertical,block_rect)
                elif previous_block.y == next_block.y:
                    screen.blit(self.body_horizontal,block_rect)
                else:
                    if previous_block.x == -1 and next_block.y == -1 or previous_block.y == -1 and next_block.x == -1:
                        screen.blit(self.body_tl,block_rect)
                    elif previous_block.x == -1 and next_block.y == 1 or previous_block.y == 1 and next_block.x == -1:
                        screen.blit(self.body_bl,block_rect)
                    elif previous_block.x == 1 and next_block.y == -1 or previous_block.y == -1 and next_block.x == 1:
                        screen.blit(self.body_tr,block_rect)
                    elif previous_block.x == 1 and next_block.y == 1 or previous_block.y == 1 and next_block.x == 1:
                        screen.blit(self.body_br,block_rect)
            

    def update_head_graphics(self):
        """Updates the head graphics of the snake""" 

        head_relation = self.body[1] - self.body[0]
        if head_relation == Vector2(1,0): self.head = self.head_left
        elif head_relation == Vector2(-1,0): self.head = self.head_right
        elif head_relation == Vector2(0,1): self.head = self.head_up
        elif head_relation == Vector2(0,-1): self.head = self.head_down

    def update_tail_graphics(self):
        """Updates the tail graphics of the snake"""

        tail_relation = self.body[-2] - self.body[-1]
        if tail_relation == Vector2(1,0): self.tail = self.tail_left
        elif tail_relation == Vector2(-1,0): self.tail = self.tail_right
        elif tail_relation == Vector2(0,1): self.tail = self.tail_up
        elif tail_relation == Vector2(0,-1): self.tail = self.tail_down

    def move_snake(self):
        """Moves the snake"""

        if self.new_block == True:
            body_copy = self.body[:]  
            body_copy.insert(0, self.body[0] + self.direction)  
            self.body = body_copy[:]
            self.new_block = False
        else:
            body_copy = self.body[:-1]  
            body_copy.insert(0, self.body[0] + self.direction)  
            self.body = body_copy[:]

    def add_block(self):
        """Adds another block to the snake"""
        self.new_block = True

    def play_crunch_sound(self):
        """Plays the crunch sound"""
        self.crunch_sound.play()

    def reset(self):
        """Resets the snake back to its start position"""
        self.body = [Vector2(5,10),Vector2(4,10),Vector2(3,10)]
        self.direction = Vector2(0,0)


class FRUIT:
    """Handles the fruit's position"""

    def __init__(self):
        self.randomize() # calls the randomize method

    def draw_fruit(self):
        """Draws the fruit"""

        # ceate a rentangle - .Rect(x,y,w,h)
        fruit_rect = pygame.Rect(int(self.pos.x * cell_size), int(self.pos.y * cell_size), cell_size, cell_size)

        screen.blit(apple,fruit_rect)
        # pygame.draw.rect(screen, (126,166,114), fruit_rect)

    def randomize(self):
        """Creates a random position for the fruit and places it there"""
        self.x = random.randint(0,cell_number - 1) 
        self.y = random.randint(0,cell_number - 1) 
        self.pos = Vector2(self.x,self.y)


class MAIN:
    """Contains the game logic""" 

    def __init__(self):
        """Initializes the game and creates the snake and fruit objects."""
        self.snake = SNAKE()
        self.fruit = FRUIT()

    def update(self):
        """Updates the game."""
        self.snake.move_snake() # lets the snake move
        self.check_collision()  # lets the snake go over the fruit
        self.check_fail() # checks if the snake hits the wall or itself

    def draw_elements(self):
        """Draws all game elements onto the screen."""
        self.draw_grass()
        self.fruit.draw_fruit()
        self.snake.draw_snake()
        self.draw_score() 

    def check_collision(self):
        """Handles when the snake eats the fruit"""
        if self.fruit.pos == self.snake.body[0]:
            self.fruit.randomize() # reposition the fruit
            self.snake.add_block() # add another block to the snake
            self.snake.play_crunch_sound() # plays the crunch sound when the snake eats the apple

        for block in self.snake.body[1:]:
            if block == self.fruit.pos:
                self.fruit.randomize()

    def check_fail(self):
        """Checks if snake hits the wall or itself"""

        # check if the snake is outside of the screen
        if not 0 <= self.snake.body[0].x < cell_number or not 0 <= self.snake.body[0].y < cell_number :
            self.game_over()

        # check if the snake hits itself
        for block in self.snake.body[1:]:
            if block == self.snake.body[0]:
                self.game_over()

    def game_over(self):
        """Restarts the game and resets the snake back to its start position"""
        self.snake.reset()
        
    def draw_grass(self):
        """Draws the grass in the background of the game screen"""

        grass_color = (167,209,61)

        for row in range(cell_number):
            if row % 2 == 0:
                for col in range(cell_number):
                    if col % 2 == 0:
                        grass_rect = pygame.Rect(col * cell_size,row * cell_size,cell_size,cell_size)
                        pygame.draw.rect(screen,grass_color,grass_rect)
            else:
                for col in range(cell_number):
                    if col % 2 != 0:
                        grass_rect = pygame.Rect(col * cell_size,row * cell_size,cell_size,cell_size)
                        pygame.draw.rect(screen,grass_color,grass_rect)

    def draw_score(self):
        """Shows the score on the screen next to an apple image."""

        # Displays score text
        score_text = str(len(self.snake.body) - 3)

        # Diplays the actual score using the font
        score_surface = game_font.render(score_text,True,(56,74,12))

        # Positions where the score is displayed
        score_x = int(cell_size * cell_number - 60)
        score_y = int(cell_size * cell_number - 40)
        score_rect = score_surface.get_rect(center = (score_x,score_y))

        # Positions the apple icon next to the score
        apple_rect = apple.get_rect(midright = (score_rect.left,score_rect.centery))

        # Draw a background rectangle behind the score and apple so it can be seen more easily
        bg_rect = pygame.Rect(apple_rect.left,apple_rect.top,apple_rect.width + score_rect.width + 6,apple_rect.height)

        pygame.draw.rect(screen,(167,209,61),bg_rect) # score background color
        screen.blit(score_surface,score_rect) # score text
        screen.blit(apple,apple_rect) # apple image
        pygame.draw.rect(screen,(56,74,12),bg_rect,2) # border around the score background

# Plays the crunch sound without a delay
pygame.mixer.pre_init(44100,-16,2,512)

# Initialize all pygame modules (sound, graphics etc)
pygame.init()

# variables
cell_size = 40
cell_number = 20

# Create a display surface (game window) with a width of 400 pixels and height of 500 pixels
screen = pygame.display.set_mode((cell_number * cell_size, cell_number * cell_size))

# limits how fast the while loop is going to run
clock = pygame.time.Clock()

# Imports the apple image
apple = pygame.image.load('Graphics/apple.png').convert_alpha()

# Allows a font to be displayed in the game
game_font = pygame.font.Font('Font/PoetsenOne-Regular.ttf', 25)

# Custom Event named SCREEN_UPDATE that is triggered by the timer
SCREEN_UPDATE = pygame.USEREVENT
# Creates the timer
pygame.time.set_timer(SCREEN_UPDATE,150) # SCREEN_UPDATE is going to be triggered every 150 milliseconds

main_game = MAIN()

# Main Game loop that keeps the game widow open until the user quits
while True:
    # Check for all events 
    for event in pygame.event.get():

        # Closes the game window if the user clicks on the X button
        if event.type == pygame.QUIT:
            # Quits pygame by closing it and stops it from running
            pygame.quit()
            # Ends any kind of code that is being run to ensure the game is going to close
            sys.exit()

        # If it's time for the snake to move 
        if event.type == SCREEN_UPDATE:
            main_game.update()

        # Checks what key is being pressed to move the snake
        if event.type == pygame.KEYDOWN:

            # Checks if the UP key is being pressed
            if event.key == pygame.K_UP:
                if main_game.snake.direction.y != 1:
                    main_game.snake.direction = Vector2(0,-1) # moves the snake up

            # Checks if the RIGHT key is being pressed
            if event.key == pygame.K_RIGHT:
                if main_game.snake.direction.x != -1:
                    main_game.snake.direction = Vector2(1,0) # moves the snake right

            # Checks if the DOWN key is being pressed
            if event.key == pygame.K_DOWN:
                if main_game.snake.direction.y != -1:
                    main_game.snake.direction = Vector2(0,1) # moves the snake down

            # Checks if the LEFT key is being pressed
            if event.key == pygame.K_LEFT:
                if main_game.snake.direction.x != 1:
                    main_game.snake.direction = Vector2(-1,0) # moves the snake left

    # fills the display sreen with a RGB color
    screen.fill((175,215,70))

    main_game.draw_elements()

    # allows you to draw all elements and lets you display it on the display surface (game window)
    pygame.display.update()

    clock.tick(60) # 60 is the framerate - how many times the while loop is going to run per second



