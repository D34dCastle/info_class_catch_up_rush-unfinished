import pygame, math,os
from random import randint
from AttaquePhase1 import *
from AttaquePhase2 import*

pygame.init()


button=Attack_button()
# Create 4 moving obstacles
obstacles = []
obstacles2=[]
obstacle3=[]







for _ in range(4):
    base = obstacle(randint(50, 850), randint(250, 750))
    mover = random_move_object(base)
    obstacles.append(mover)

for _ in range(6):
    mover2= Suivie(x_start=randint(50, 850), y_start=randint(250,750), size=25, speed=5)
    obstacles2.append(mover2)

for _ in range(4):
    mover3=rebond(x_start=randint(50, 850), y_start=randint(250,750), size=25, speed=5)
    obstacle3.append(mover3)

ball_line_attack=Ball_line(y=0,number_of_balls=7,spacing=60)
ball_line_down_attack=ball_line_down(y=900,number_of_balls=7,spacing=60)
ball_sin=Ball_sin(y=900,spacing=60)
Ball_sinus_d=Ball_sin_d(y=900,spacing=60)
Ball_sinus_b=ball_sin_b(y=900,spacing=60)
Ball_sinus_h=Ball_sin_h(y=900,spacing=60)
lines_list=[]

attack = attack_select(obstacles,ball_line_attack,ball_line_down_attack, obstacles2,obstacle3,ball_sin,Ball_sinus_d, Ball_sinus_b, Ball_sinus_h,lines_list) #/!\: insert every attacks into the object :work in progress

 

pygame.mixer.music.load(intro_path)  # first track
pygame.mixer.music.play()# play it once
# Set an event for when the intro_path music ends
MUSIC_END = pygame.USEREVENT + 1
pygame.mixer.music.set_endevent(MUSIC_END)
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            print("exiting game...")
        elif event.type == MUSIC_END:
            # Intro finished → start looping boss track
            pygame.mixer.music.load(loop_path) 
            pygame.mixer.music.set_volume(1)

            pygame.mixer.music.play(loops=-1)  # loop forever
            pygame.mixer.music.set_volume(1)


    player.move()

    screen.fill((0, 0, 0))
    button.draw(screen,player)
    player.draw(screen)
    barrier.draw(screen)
    boss.draw(screen)
    attack.select_attack(screen,player)

    pygame.display.flip()
    clock.tick(FPS)