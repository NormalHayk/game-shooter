from pygame import *
from random import randint

img_back = "galaxy.jpg"
img_hero = "rocket.png"
img_enemy = "asteroid.png"
img_bullet = "bullet.png"
img_alien = "ufo.png"
score = 0
lost = 0
life = 6

width = 700
height = 500
display.set_caption("Shooting game")
window = display.set_mode((width, height))
background = transform.scale(image.load(img_back), (width, height))

mixer.init()
mixer.music.load("space.ogg")
mixer.music.set_volume(0.01)
mixer.music.play()

sut = mixer.Sound("fire.ogg")
kalah = mixer.Sound("lose.ogg")
menang = mixer.Sound("win.wav")
kalah.set_volume(0.001)
sut.set_volume(0.001)
menang.set_volume(0.001)

font.init()
font1 = font.Font(None, 35)
font2 = font.Font(None, 120)
win = font2.render("WIN", True, (255, 255, 255))
lose = font2.render("LOSE", True, (255, 0, 0))

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, x, y, size_x, size_y, player_speed):
        sprite.Sprite.__init__(self)
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()       
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < 620:
            self.rect.x += self.speed

    def fire(self):
        bullet = Bullet(img_bullet, player.rect.centerx, player.rect.top, 10, 30, 8)
        bullets.add(bullet)
player = Player(img_hero, 100, 400, 80, 100, 10)

class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global lost, life
        if self.rect.y > height:
            self.rect.x = randint(80, width - 80)
            self.rect.y = 0
            lost = lost + 1
            life = life - 1

class Bullet(GameSprite):
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y < 0:
            self.kill()

monsters = sprite.Group()
for i in range(1, 6):
    monster = Enemy(img_enemy, randint(80, width - 80), randint(-50, 0), 80, 60, randint(4, 5))
    monsters.add(monster)

aliens = sprite.Group()
for i in range(1, 3):
    alien = Enemy(img_alien, randint(0, width - 80), randint(-50, 0), 60, 40, randint(4,5))
    aliens.add(alien)

bullets = sprite.Group()

finish = False
run = True
while run:

    for e in event.get():
        if e.type == QUIT:
            run = False
        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                if not finish:
                    player.fire()
                    sut.play()

    if not finish:
        window.blit(background, (0, 0))
        text_score = font1.render("score: " + str(score), 1, (255, 255, 255))
        window.blit(text_score, (10, 20))
        text_missed = font1.render("missed: " + str(lost), 1, (255, 255, 255))
        window.blit(text_missed, (10, 50))
        text_life = font1.render("life: " + str(life), 1, (255, 255, 255))
        window.blit(text_life, (10, 80))

        player.update()
        aliens.update()
        monsters.update()
        aliens.draw(window)
        monsters.draw(window)

        bullets.update()
        bullets.draw(window)

        player.reset()
        
        interaksi1 = sprite.groupcollide(bullets, monsters, True, True)
        interaksi2 = sprite.groupcollide(bullets, aliens, True, True)
        
        for c in interaksi1:
            score += 1
            monster = Enemy(img_enemy, randint(80, width - 80), randint(-50, 0), 80, 60, randint(4, 5))
            monsters.add(monster)
            
        for c in interaksi2:
            score += 1
            alien = Enemy(img_alien, randint(0, width - 80), randint(-50, 0), 60, 40, randint(4,5))
            aliens.add(alien)

        if lost >= 6 or life <= 0:
            mixer.music.stop()
            kalah.play()
            window.blit(background, (0, 0))
            text_score = font1.render("score: " + str(score), True, (255, 255, 255))
            text_missed = font1.render("missed: " + str(lost), True, (255, 255, 255))
            text_life = font1.render("life: " + str(life), True, (255, 255, 255))
            window.blit(text_score, (10, 20))
            window.blit(text_missed, (10, 50))
            window.blit(text_life, (10, 80))
            window.blit(lose, (255, 215))
            display.update()
            finish = True
            time.delay(2000)

        if score >= 15:
            mixer.music.stop()
            menang.play()
            window.blit(background, (0, 0))
            text_score = font1.render("score: " + str(score), True, (255, 255, 255))
            text_missed = font1.render("missed: " + str(lost), True, (255, 255, 255))
            text_life = font1.render("life: " + str(life), True, (255, 255, 255))
            window.blit(text_score, (10, 20))
            window.blit(text_missed, (10, 50))
            window.blit(text_life, (10, 80))
            window.blit(win, (270, 215))
            display.update()
            finish = True
            time.delay(2000)

        display.update()
    else:
        finish = False
        score = 0
        lost = 0
        life = 6
        for b in bullets:
            b.kill()
        for m in monsters:
            m.kill()
        for a in aliens:
            a.kill()
        
        time.delay(1500)
        mixer.music.play()
        for i in range(1, 6):
            monster = Enemy(img_enemy, randint(80, width - 80), randint(-50, 0), 80, 60, randint(4, 5))
            monsters.add(monster)
        for i in range(1, 3):
            alien = Enemy(img_alien, randint(0, width - 80), randint(-50, 0), 60, 40, randint(4,5))
            aliens.add(alien)

    time.delay(50)