#Create your own shooter
from pygame import *
from random import randint
from time import time as timer

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        sprite.Sprite.__init__(self)

        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed = player_speed

        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        #_____________numpang lalu_____________________
        if keys[K_a] and self.rect.x > 5:
            self.rect.x -= self.speed
        #______________numpang lalu_____________________
        if keys[K_d] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
    def fire(self):
        bullet = Bullet('bullet.png', self.rect.centerx, self.rect.top, 15, 20, 15)
        bullets.add(bullet)

class Enemy(GameSprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed, is_asteroid):
        super().__init__(player_image, player_x, player_y, size_x, size_y, player_speed)
        self.is_asteroid = is_asteroid
    def update(self):
        self.rect.y += self.speed
        global missed
        if self.rect.y > win_height:
            self.rect.x = randint(80, win_width - 80)
            self.rect.y = -40
            if not self.is_asteroid:
                missed += 1

    def update(self):
        self.rect.y += self.speed
        if self.rect.y > win_height:
            self.rect.x = randint(80, win_width - 80)
            self.rect.y = -40


class Bullet(GameSprite):
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y < 0:
            self.kill()


mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()
fire_sound = mixer.Sound('fire.ogg')

font.init()
font1 = font.Font(None, 80)
font2 = font.Font(None, 36)
win = font1.render('You win!!! yeuuuuu', True, (255, 255, 255))
kalah = font1.render('You lose!!!', True, (255, 0, 0))

scored = 0
missed = 0

win_width = 700
win_height = 500

display.set_caption('UFO BETA 1.4 shotter')

window = display.set_mode((win_width, win_height))
background = transform.scale(image.load('galaxy.jpg'), (win_width, win_height))

#_______________numpang lalu_________________
ship = Player('rocket.png', 5, win_height - 100, 80, 100, 10)

ufo = sprite.Group()
for i in range(1, 6):
    monsters = Enemy('ufo.png', randint(80, win_width - 80), -40, 80, 50, randint(1, 5),False)
    ufo.add(monsters)

bullets = sprite.Group()

asteroids = sprite.Group()
for i in range(1, 3):
    batu = Enemy('asteroid.png',randint(80, win_width - 80), -40, 80, 50, randint(1, 5),True)
    asteroids.add(batu)

life = 5
num_fire = 0
reload_time = False
finish = False
run = True
max_lost = 3


while run:
    for e in event.get():
        if e.type == QUIT:
            run = False
        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                if num_fire < 7 and reload_time == False:
                    num_fire += 1
                    fire_sound.play()
                    ship.fire()
                    
                if num_fire >= 7 and reload_time == False:
                    reload_time = True
                    last_time = timer()



    if not finish:
        window.blit(background, (0, 0))
        text_score = font2.render('Score:' + str(scored), True, (255, 255, 255))
        window.blit(text_score, (10, 20))
        text_missed = font2.render('Missed:' + str(missed), True, (255, 255, 255))
        window.blit(text_missed, (10, 50))

        if life >= 5:
            life_color = (255, 255, 255)
        if life == 2:
            life_color = (255, 255, 87)
        if life == 1:
            life_color = (255, 0, 0)

        text_life = font1.render(str(life), 1, life_color )
        window.blit(text_life,(650, 10))

        if reload_time == True:
            now_time = timer()
            if now_time - last_time < 3:
                reload_text = font2.render('Reload!....', True, (150, 0, 0))
                window.blit(reload_text, (260, 450))
            else:
                num_fire = 0
                reload_time = False

        ufo.update()
        bullets.update()
        asteroids.update()

        ufo.draw(window)
        bullets.draw(window)
        asteroids.draw(window)

        ship.reset()
        ship.update()

        collides = sprite.groupcollide(ufo, bullets, True, True)
        for i in collides:
            scored += 1
            monster = Enemy('ufo.png', randint(80, win_width - 80), -40, 80, 50, randint(1, 10),False)
            ufo.add(monster) 

        if missed > max_lost:
            finish = True 
            window.blit(kalah, (200, 200))

        #if sprite.spritecollide(ship, ufo, False):
            #finish = True
            #window.blit(kalah, (200, 200))

        if sprite.spritecollide(ship, ufo, False) or sprite.spritecollide(ship, asteroids, False):
            sprite.spritecollide(ship, ufo, True)
            sprite.spritecollide(ship, ufo, True)
            life -= 1

        if scored >= 10:
            finish == True
            window.blit(win, (125, 200))

    display.update()
    time.delay(30)
