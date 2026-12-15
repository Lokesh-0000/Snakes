import pygame
import random
import os

pygame.mixer.init()


pygame.init()

#Display
width=700
height=450
screen=pygame.display.set_mode((width,height))
pygame.display.set_caption("Snakes with Zhakash")
pygame.display.update()

#Background
bg=pygame.image.load('snakes.WEBP')
bg=pygame.transform.scale(bg,(width,height)).convert_alpha()
bg1=pygame.image.load('game over.JPG')
bg1=pygame.transform.scale(bg1,(width,height)).convert_alpha()

#Colors
white=(255,255,255)
black=(0,0,0)
green=(0,255,0)
red=(255,0,0)
blue=(0,0,255)
yellow=(255,255,0)
orange=(255,150,0)

#Logic
clock=pygame.time.Clock()
font=pygame.font.SysFont(None,50)

def text_screen(text,color,x,y):
    screen_text=font.render(text,True,color)
    screen.blit(screen_text,[x,y])

def plot_snake(screen,color,snk_list,snake_size):
    for x,y in snk_list:
        pygame.draw.rect(screen,color,[x,y,snake_size,snake_size])

def welcome():
    
    exit_=False
    while not exit_:
        screen.fill(black)
        screen.blit(bg,(0,0))
        text_screen('Press Spacebar to Play',white,170,320)
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                exit_=True
            if event.type==pygame.KEYDOWN:
                if event.key==pygame.K_ESCAPE:
                    exit_=True
                if event.key==pygame.K_SPACE:
                    gameloop()

        pygame.display.update()
        clock.tick(30)
    pygame.quit()
    quit()
    
def gameloop():
    exit_=False
    over_=False
    snake_x=350
    snake_y=225
    snake_size=15
    snk_list=[]
    snk_len=1
    food_lst=[]
    while True:
        food_x=random.randint(20,width//2)
        food_y=random.randint(20,height//2)
        food_lst.append(food_x)
        food_lst.append(food_y)
        if food_lst not in snk_list:
            break
    vel_x=0
    vel_y=0
    vel=5
    score=0
    fps=30

    with open('Snakes Highscore.txt','r') as f:
        hiscore=f.read()
    
    while not exit_:
        
        if over_==True:
            screen.fill(black)
            screen.blit(bg1,(0,0))
            text_screen(cause,orange,width/2-s,height/2+50)
            text_screen('Score= '+str(score)+'    High Score= '+str(hiscore),green,width/2-250,height/2+100)
            text_screen('Press Spacebar to continue',white,width/2-240,height/2+150)
            
            
            for event in pygame.event.get():
                if event.type==pygame.QUIT:
                    exit_=True
                if event.type==pygame.KEYDOWN:
                    if event.key==pygame.K_ESCAPE:
                        exit_=True
                    if event.key==pygame.K_SPACE:
                        welcome()
        else:
            for event in pygame.event.get():
                if event.type==pygame.QUIT:
                    exit_=True
                if event.type==pygame.KEYDOWN:
                    if event.key==pygame.K_ESCAPE:
                        exit_=True
                    if event.key==pygame.K_RIGHT:
                        vel_x=+vel
                        vel_y=0
                    if event.key==pygame.K_DOWN:
                        vel_y=+vel
                        vel_x=0
                    if event.key==pygame.K_LEFT:
                        vel_x=-vel
                        vel_y=0
                    if event.key==pygame.K_UP:
                        vel_y=-vel
                        vel_x=0
                    if event.key==pygame.K_b:
                        score+=10
                        snk_len+=5

            snake_x+=vel_x
            snake_y+=vel_y
            if snake_x<0 or snake_x>width or snake_y<0 or  snake_y>height:
                pygame.mixer.music.load('gameover.mp3')
                pygame.mixer.music.play()
                over_=True
                cause='Tried to go Beyond The Limits'
                s=250
            
            if abs(snake_x-food_x)<10 and abs(snake_y-food_y)<10:
                pygame.mixer.music.load('point.mp3')
                pygame.mixer.music.play()
                score+=10
                snk_len+=5
                if score>int(hiscore):
                    hiscore=score
                    with open('Snakes Highscore.txt','w') as f:
                        f.write(str(hiscore))
                
                food_x=random.randint(20,width//2)
                food_y=random.randint(20,height//2)
            
            head=[]
            head.append(snake_x)
            head.append(snake_y)
            snk_list.append(head)

            if len(snk_list)>snk_len:
                del snk_list[0]

            if head in snk_list[:-1]:
                pygame.mixer.music.load('gameover.mp3')
                pygame.mixer.music.play()
                over_=True
                cause='Tried to Eat Itself'
                s=150
            
            screen.fill(black)
            text_screen('Score= '+str(score)+'    High Score= '+str(hiscore),white,10,10)
            plot_snake(screen,green,snk_list,snake_size)
            pygame.draw.rect(screen,yellow,[food_x,food_y,snake_size,snake_size])
        pygame.display.update()
        clock.tick(fps)

    pygame.quit()
    quit()
welcome()