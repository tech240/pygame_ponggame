#----------------------------------------------------
#import pygame,random.time
import pygame as p
import random

p.init()

#----------------------------------------------------
#setup display
WIDTH = 600
HEIGHT = 600
screen = p.display.set_mode((WIDTH,HEIGHT))
p.display.set_caption("pong game")

#se time clock
clock = p.time.Clock()

#---------------------------------------------------
#score board def
score_A = 0
score_B = 0
def score_board(score_A,score_B):
    font = p.font.SysFont(None,36)
    textA = font.render(f'Score: {score_A}', True, (255,0,0))
    screen.blit(textA,(10,10))

    textB = font.render(f'Score: {score_B}', True, (255,0,0))
    screen.blit(textB,(10,HEIGHT - 40))

#---------------------------------------------------
#player A
A_x = 250
A_y = 50

#player B
B_x = 250
B_y = 530

#Players size
P_W = 100
P_H = 20


#ball
ball_x = random.randint(0,WIDTH-50)
ball_y = random.randint(0,HEIGHT-50)
ball_dx = 5
ball_dy = 5

#reset ball
def reset_ball():
    global ball_x,ball_y
    ball_x = random.randint(0,WIDTH-P_W)
    ball_y = random.randint(0,HEIGHT-P_W)

#---------------------------------------------------------
#keyboard A def
def key_A():
    global A_x
    if keys[p.K_LEFT]:
        A_x -= 10
    if keys[p.K_RIGHT]:
        A_x += 10
    A_x = max(0, min(A_x, WIDTH - P_W))

#keyboard B def
def key_B():
    global B_x
    if keys[p.K_a]:
        B_x -= 10
    if keys[p.K_d]:
        B_x += 10
    B_x = max(0, min(B_x, WIDTH - P_W))

#---------------------------------------------------------------------
#main loop
running = True
while running:
    clock.tick(60)
    #event handeling get events -----------------
    for event in p.event.get():
        #event type quit
        if event.type == p.QUIT:
            running = False
    
    #players moves ------------------------------
    keys = p.key.get_pressed()
    key_A()
    key_B()

    #ball movement-------------------------------
    ball_x += ball_dx
    ball_y += ball_dy
    
    #ball and left/right wall collision
    if ball_x <= 20 or ball_x >= WIDTH - 20:
        ball_dx *= -1

    #all items add to rect-----------------------
    player_A = p.Rect(A_x,A_y,P_W,P_H)
    player_B = p.Rect(B_x,B_y,P_W,P_H)
    ball_Rect = p.Rect(ball_x-20,ball_y-20,40,40)

    #ball and top collision     
    if ball_y <= 20:
        score_B +=10
        reset_ball()
    
    #ball and bottom collision
    if ball_y >= HEIGHT - 20:
        score_A +=10
        reset_ball()

    #player A and ball collision
    if ball_Rect.colliderect(player_A):
        ball_dy *= -1

    #player B and ball collision
    if ball_Rect.colliderect(player_B):
        ball_dy *= -1


            #Draw All ------------------
    #draw screen
    screen.fill((0,0,0))

    #draw player A and B

    p.draw.rect(screen,(255,0,255),player_A)
    p.draw.rect(screen,(155,200,255),player_B)

    #draw ball
    p.draw.circle(screen,(0,245,230),(int(ball_x),int(ball_y)),20)

    #draw score
    score_board(score_A,score_B)

    #update screen
    p.display.update()

#pygame quit
p.quit()