from element_jeux import*


class Ball_sin(affect_player):
    """Makes up multiple line of obstacles that move in sync and respawn with random x"""
    def __init__(self, y, spacing):
        self.number_of_balls =1
        self.spacing = spacing
        self.balls = []
        self.last_move = pygame.time.get_ticks()
        self.cooldown = 2000
        self.ball_x = 0
        self.ball_y = HEIGHT
        self.ball_radius = 20
        self.amplitude = 100  # Amplitude A
        self.frequency_factor = 0.05  # Facteur pour la pulsation omega*t
        self.x_speed = 3
        self.time_counter = 0
        self.time_counter=0
        self.screen_width=HEIGHT

        # initial horizontal start
        self.x_start = randint(50, 850 - (self.number_of_balls * self.spacing))
        for i in range(self.number_of_balls):
            ball = obstacle(self.x_start + i * self.spacing, y)
            self.balls.append(ball)

    def draw_and_pattern(self, screen, player=None):
        self.time_counter += 1
        self.ball_x += self.x_speed
        if self.ball_x > self.screen_width + self.ball_radius:
            self.ball_x = -self.ball_radius
        self.new_x_start = None
        self.ball_y = self.amplitude * math.sin(self.frequency_factor * self.time_counter) + (HEIGHT // 2)

        
        # Dessiner le cercle et créer le Rect
        ball_rect = pygame.draw.circle(screen, (255, 0, 255), (int(self.ball_x), int(self.ball_y)), self.ball_radius)
        
        # Mettre à jour l'attribut .circle du seul objet dans la liste self.balls
        if self.balls:
            self.balls[0].circle = ball_rect


class Ball_sin_d(affect_player):
    """Makes up multiple line of obstacles that move in sync and respawn with random x"""
    def __init__(self, y, spacing):
        self.number_of_balls =1
        self.spacing = spacing
        self.balls = []
        self.last_move = pygame.time.get_ticks()
        self.cooldown = 2000
        self.ball_x = HEIGHT 
        self.ball_y = 0
        self.ball_radius = 20
        self.amplitude = 100  # Amplitude A
        self.frequency_factor = 0.05  # Facteur pour la pulsation omega*t
        self.x_speed = 3
        self.time_counter = 0
        self.screen_width=HEIGHT

        # initial horizontal start
        self.x_start = randint(50, 850 - (self.number_of_balls * self.spacing))
        for i in range(self.number_of_balls):
            ball = obstacle(self.x_start + i * self.spacing, y)
            self.balls.append(ball)

    def draw_and_pattern(self, screen, player=None):
        self.time_counter -= 1
        self.ball_x -= self.x_speed
        if self.ball_x < 10 :
            self.ball_x = self.screen_width
        self.new_x_start = None
        self.ball_y = self.amplitude * math.sin(self.frequency_factor * self.time_counter) + (HEIGHT // 2)

        
        # Dessiner le cercle et créer le Rect
        ball_rect = pygame.draw.circle(screen, (255, 0, 255), (int(self.ball_x), int(self.ball_y)), self.ball_radius)
        
        # Mettre à jour l'attribut .circle du seul objet dans la liste self.balls
        if self.balls:
            self.balls[0].circle = ball_rect


        
class Ball_sin_h(affect_player):
    def __init__(self, y, spacing):
        self.number_of_balls =1
        self.spacing = spacing
        self.balls = []
        self.last_move = pygame.time.get_ticks()
        self.cooldown = 2000
        self.ball_x = 0
        self.ball_y = WIDTH
        self.ball_radius = 20
        self.amplitude = 100  # Amplitude A
        self.frequency_factor = 0.05  # Facteur pour la pulsation omega*t
        self.y_speed = 3
        self.time_counter = 0
        self.screen_width=WIDTH

        # initial horizontal start
        self.x_start = randint(50, 850 - (self.number_of_balls * self.spacing))
        for i in range(self.number_of_balls):
            ball = obstacle(self.x_start + i * self.spacing, y)
            self.balls.append(ball)

    def draw_and_pattern(self, screen, player=None):
        self.time_counter += 1
        self.ball_y += self.y_speed
        if self.ball_y > self.screen_width - self.ball_radius:
            self.ball_y = +self.ball_radius
        self.new_x_start = None
        self.ball_x = self.amplitude * math.sin(self.frequency_factor * self.time_counter) + (HEIGHT // 2)

        
       # Dessiner le cercle et créer le Rect
        ball_rect = pygame.draw.circle(screen, (255, 0, 255), (int(self.ball_x), int(self.ball_y)), self.ball_radius)
        
        # Mettre à jour l'attribut .circle du seul objet dans la liste self.balls
        if self.balls:
            self.balls[0].circle = ball_rect






class ball_sin_b(affect_player):
    def __init__(self, y, spacing):
        self.number_of_balls =1
        self.spacing = spacing
        self.balls = []
        self.last_move = pygame.time.get_ticks()
        self.cooldown = 2000
        self.ball_x = 0
        self.ball_y = WIDTH
        self.ball_radius = 20
        self.amplitude = 100  # Amplitude A
        self.frequency_factor = 0.05  # Facteur pour la pulsation omega*t
        self.y_speed = 3
        self.time_counter = 0
        self.screen_width=WIDTH

        # initial horizontal start
        self.x_start = randint(50, 850 - (self.number_of_balls * self.spacing))
        for i in range(self.number_of_balls):
            ball = obstacle(self.x_start + i * self.spacing, y)
            self.balls.append(ball)

    def draw_and_pattern(self, screen, player=None):
        self.time_counter -= 1
        self.ball_y -= self.y_speed
        if self.ball_y > self.screen_width - self.ball_radius:
            self.ball_y = +self.ball_radius
        self.new_x_start = None
        self.ball_x = self.amplitude * math.sin(self.frequency_factor * self.time_counter) + (HEIGHT // 2)

        
        # Dessiner le cercle et créer le Rect
        ball_rect = pygame.draw.circle(screen, (255, 0, 255), (int(self.ball_x), int(self.ball_y)), self.ball_radius)
        
        # Mettre à jour l'attribut .circle du seul objet dans la liste self.balls
        if self.balls:
            self.balls[0].circle = ball_rect

