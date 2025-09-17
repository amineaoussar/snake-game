import pygame
import random
import time
from pygame.math import Vector2

pygame.init()

direction ="right"
colision_check = False

game_over = False

cell_numbers =10 
cell_size = 50

screen = pygame.display.set_mode((cell_numbers*cell_size,cell_numbers*cell_size))
pygame.display.set_caption("Snake")

clock = pygame.time.Clock()





class Snake:
    
    def __init__(self):
        self.body = [Vector2(4,5),Vector2(3,5),Vector2(2,5)]


    def draw(self):
        for part in self.body:
            part_rect = (part.x*cell_size,part.y*cell_size,cell_size,cell_size)
            pygame.draw.rect(screen,("Green"),part_rect,0,7)
    
    def move(self):
        global colision_check

        if direction == "right":
            
            self.body.insert(0,Vector2(self.body[0].x + 1,self.body[0].y))
            

        elif direction == "left":
            self.body.insert(0,Vector2(self.body[0].x -1,self.body[0].y))
            

        elif direction == "up":
            self.body.insert(0,Vector2(self.body[0].x,self.body[0].y -1))
            

        elif direction == "down":
            self.body.insert(0,Vector2(self.body[0].x,self.body[0].y +1))
            

        if colision_check== False:
            self.body.pop()
        else:
             colision_check = False

    
    def wall_collision(self):

        if self.body[0].x >= 10:
            self.body[0].x = 0
        elif self.body[0].x < 0:
            self.body[0].x = 9
        if self.body[0].y >= 10:
            self.body[0].y = 0
        elif self.body[0].y < 0:
            self.body[0].y = 9
    
    def self_collision(self):
        global game_over
        for part in self.body[1:]:
            if part.x == self.body[0].x and part.y == self.body[0].y:
                game_over = True

class Food:
    def __init__(self):
        self.position = Vector2(7,7)

    def draw(self):
        food_rect = (self.position.x*cell_size,self.position.y*cell_size,cell_size,cell_size)
        pygame.draw.rect(screen,"red",food_rect,0,100)
        
    def collision(self):
        global colision_check
        
        if self.position in snake.body:
            self.position.x = random.randint(0,9)    
            self.position.y = random.randint(0,9)
            colision_check = True



snake = Snake()
food = Food()


while game_over == False:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over = True
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and direction != "down":
                direction = "up"
            elif event.key == pygame.K_DOWN and direction != "up":
                direction = "down"
            elif event.key == pygame.K_RIGHT and direction != "left":
                direction = "right"
            elif event.key == pygame.K_LEFT and direction != "right":
                direction = "left"
                
        
    
    if snake.body[0].x == food.position.x and snake.body[0].y == food.position.y:
        colision_check = True
        
    

    screen.fill("Black")

    snake.move()
    snake.wall_collision()
    snake.self_collision()
    
    
    food.collision()

    

    food.draw()
    snake.draw()
    

    
    
    pygame.display.flip()
    clock.tick(10)

pygame.quit()