from element_jeux import*
from random import randint
import math, pygame







class random_move_object(affect_player):
    def __init__(self,obstacle):
        self.x=obstacle.x
        self.y=obstacle.y
        self.size=obstacle.size
        self.speed=obstacle.speed
        self.last_move = pygame.time.get_ticks()  # store last hit registered
        self.cooldown = 1000  # 2 seconds before it can affect the player again
        self.target=(randint(50,850),randint(250,750))
        self.reset_attack=pygame.time.get_ticks()  # store last reset time

    def draw_and_pattern(self,screen):
        pygame.draw.circle(screen,(255,0,255),(self.x,self.y),self.size)

        now=pygame.time.get_ticks() #delay for the movement patterns
        if now - self.reset_attack > 1000:  # reset target every 3 seconds
            self.target=(randint(50,750),randint(250,750))
            self.reset_attack = now
        
        tx,ty=self.target
        dx=tx - self.x
        dy=ty - self.y
        dist=math.hypot(dx,dy)
        if dist > 1:
            self.x += (dx / dist) * self.speed
            self.y += (dy / dist) * self.speed
        
        self.circle=pygame.draw.circle(screen,(255,0,255),(int(self.x),int(self.y)),self.size)

    

    def _reached_target(self):
        return math.hypot(self.target[0] - self.x, self.target[1] - self.y) < 5
    


class Ball_line(affect_player):
    """Makes up multiple line of obstacles that move in sync and respawn with random x"""
    def __init__(self, y, number_of_balls, spacing):
        self.number_of_balls = number_of_balls
        self.spacing = spacing
        self.balls = []
        self.last_move = pygame.time.get_ticks()
        self.cooldown = 2000

        # initial horizontal start
        self.x_start = randint(50, 850 - (self.number_of_balls * self.spacing))
        for i in range(self.number_of_balls):
            ball = obstacle(self.x_start + i * self.spacing, y)
            self.balls.append(ball)

    def draw_and_pattern(self, screen, player=None):
        new_x_start = None
        for i, ball in enumerate(self.balls):
            ball.y += 5  # move down

            if ball.y > 900:
                if new_x_start is None:
                    # pick new x_start away from player
                    min_distance = 100
                    max_attempts = 10
                    for _ in range(max_attempts):
                        candidate_x = randint(50, 850 - (self.number_of_balls * self.spacing))
                        if player is None or abs(candidate_x - player.x) > min_distance:
                            new_x_start = candidate_x
                            break
                # reset y
                ball.y = 0
                ball.x = new_x_start + i * self.spacing

            ball.circle = pygame.draw.circle(screen, (255,0,255), (ball.x, int(ball.y)), ball.size)

    

class ball_line_down(affect_player):
    """same as ball line but on the opposite side"""
    def __init__(self, y, number_of_balls, spacing):
        self.number_of_balls = number_of_balls
        self.spacing = spacing
        self.balls = []
        self.last_move = pygame.time.get_ticks()
        self.cooldown = 2000

        # initial horizontal start
        self.x_start = randint(50, 850 - (self.number_of_balls * self.spacing))
        for i in range(self.number_of_balls):
            ball = obstacle(self.x_start + i * self.spacing, y)
            self.balls.append(ball)

    def draw_and_pattern(self, screen, player=None):
        new_x_start = None
        for i, ball in enumerate(self.balls):
            ball.y -= 5  # move up

            if ball.y < 0:
                if new_x_start is None:
                    # pick new x_start away from player
                    min_distance = 100
                    max_attempts = 10
                    for _ in range(max_attempts):
                        candidate_x = randint(50, 850 - (self.number_of_balls * self.spacing))
                        if player is None or abs(candidate_x - player.x) > min_distance:
                            new_x_start = candidate_x
                            break
                # reset y
                ball.y = 900
                ball.x = new_x_start + i * self.spacing

            ball.circle = pygame.draw.circle(screen, (255,0,255), (ball.x, int(ball.y)), ball.size)

    


class Suivie(affect_player):
    def __init__(self, x_start=450, y_start=450, size=25, speed=5,spacing=60):
        self.x=x_start
        self.y=y_start
        self.size=size
        self.speed=speed
        self.last_move = pygame.time.get_ticks()  # store last hit registered
        self.cooldown = 1000  # 2 seconds before it can affect the player again
        self.target=()
        self.reset_attack=pygame.time.get_ticks()  # store last reset time
        self.spacing=spacing
        self.balls = []

        

    def draw_and_pattern(self,screen,players):
        pygame.draw.circle(screen,(255,0,255),(self.x,self.y),self.size)

        now=pygame.time.get_ticks() #delay for the movement patterns
        if now - self.reset_attack > 2000:  # reset target every 3 seconds
            random_x = randint(-100, 300) 
            random_y = randint(-100, 300)
            self.target = (players.x + players.size // 2 + random_x, players.y + players.size // 2 + random_y)
            self.reset_attack = now
        
        tx,ty=self.target
        dx=tx - self.x
        dy=ty - self.y
        dist=math.hypot(dx,dy)
        if dist > 1:
            self.x += (dx / dist) * self.speed
            self.y += (dy / dist) * self.speed
        
        self.circle=pygame.draw.circle(screen,(255,0,255),(int(self.x),int(self.y)),self.size)

    


class rebond(affect_player):
    def __init__(self, x_start=450, y_start=450, size=25, speed=5,spacing=60):
        self.x=x_start
        self.y=y_start
        self.size=size
        self.speed=speed
        self.last_move = pygame.time.get_ticks()  # store last hit registered
        self.cooldown = 1000  # 2 seconds before it can affect the player again
        self.target=()
        self.reset_attack=pygame.time.get_ticks()  # store last reset time
        self.spacing=spacing
        self.balls = []
        self.dx = 1
        self.dy = 1


    def draw_and_pattern(self,screen,players):
        self.x += self.dx * self.speed
        self.y += self.dy * self.speed
        self.speed=3
        pygame.draw.circle(screen,(255,0,255),(self.x,self.y),self.size)
        avant=True
        now=pygame.time.get_ticks() #delay for the movement patterns
        if abs(players.x-self.x)<150 and abs(players.y-self.y)<150:
            self.target = (players.x + players.size // 2, players.y + players.size // 2)
            tx,ty=self.target
            dx=tx - self.x
            dy=ty - self.y
            dist=math.hypot(dx,dy)
            self.speed=3
            if dist > 1:
                self.x += (dx / dist) * self.speed
                self.y += (dy / dist) * self.speed
        
            self.circle=pygame.draw.circle(screen,(255,0,255),(int(self.x),int(self.y)),self.size)
        else:
            if self.x <= barrier.x or self.x + self.size >= barrier.x + barrier.width:
                self.dx *= -1
                if self.x - self.size <= barrier.x:
                    self.x = barrier.x + self.size
                elif self.x + self.size >= barrier.x + barrier.width:
                    self.x = barrier.x + barrier.width - self.size
        
            if self.y <= barrier.y or self.y + self.size >= barrier.y + barrier.height:
                self.dx *=-1
                if self.x - self.size <= barrier.x:
                    self.x = barrier.x + self.size
                elif self.x + self.size >= barrier.x + barrier.width:
                    self.x = barrier.x + barrier.width - self.size

            if self.y - self.size <= barrier.y: # Bord supérieur du carré
                self.dy *= -1 # Inverse la direction verticale
                self.y = barrier.y + self.size # Repositionne pour éviter de rester coincé
            
            elif self.y + self.size >= barrier.y + barrier.height: # Bord inférieur du carré
                self.dy *= -1 # Inverse la direction verticale
                self.y = barrier.y + barrier.height - self.size

            self.circle=pygame.draw.circle(screen,(255,0,255),(int(self.x),int(self.y)),self.size)




    



