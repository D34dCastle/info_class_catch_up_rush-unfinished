import pygame, math,os
from random import randint



pygame.mixer.init()
WIDTH, HEIGHT = 1000, 850
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("info class catch up rush - boss fight")

clock = pygame.time.Clock()
FPS = 75


# soundtracks and sound effects of the game
folder = os.path.dirname(__file__)  # folder where the .py file is
intro_path = os.path.join(folder, "boss_1.mp3")
loop_path = os.path.join(folder, "boss_loop.mp3")
pygame.mixer.music.set_volume(1) 

slash_path = os.path.join(folder, "undertale_slash.mp3")
slash_sound = pygame.mixer.Sound(slash_path)

dammage_path=os.path.join(folder,"dammage_sound_undertale.mp3")
dammage_sound=pygame.mixer.Sound(dammage_path)

low_health=os.path.join(folder,"YOU_LOW_HEALTH.mp3")
low_health_sound=pygame.mixer.Sound(low_health)
low_health_sound.set_volume(1) 


warning_sound=os.path.join(folder,"warning.mp3")
warning_sound_effect=pygame.mixer.Sound(warning_sound)
warning_sound_effect.set_volume(0.1)

attack_line_sound=os.path.join(folder,"attack_line.mp3")
attack_line_sound_effect=pygame.mixer.Sound(attack_line_sound)
attack_line_sound_effect.set_volume(0.1)


