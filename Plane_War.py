import pygame
import random

FPS=60
WIDTH=500
HEIGHT=600
AQUA=(0,255,255)
GREEN=(0,255,0)
RED=(255,0,0)
YELLOW=(255,255,0)

pygame.init()
screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption('飞机大战')
clock=pygame.time.Clock()

#角色玩家
class Player(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image=pygame.Surface((50,40))
        self.image.fill((GREEN))
        self.rect=self.image.get_rect()
        self.rect.centerx=WIDTH/2
        self.rect.bottom=HEIGHT-30

        self.speedx=5
        self.shoot_delay = 100  # 射击冷却时间（毫秒）
        self.last_shot = pygame.time.get_ticks()  # 上次射击时间

    def update(self):
    
        key_press=pygame.key.get_pressed()
        if key_press[pygame.K_LEFT]:
            self.rect.x-=self.speedx
        if key_press[pygame.K_RIGHT]:
            self.rect.x+=self.speedx
        if self.rect.right>WIDTH:
            self.rect.right=WIDTH
        if self.rect.left<0:
            self.rect.left=0
        
        # 按住空格持续射击
        if key_press[pygame.K_SPACE]:
            now = pygame.time.get_ticks()
            if now - self.last_shot > self.shoot_delay:
                self.last_shot = now
                self.shoot()

    def shoot(self):
        bullet=Bullet(self.rect.centerx,self.rect.centery)
        all_sprites.add(bullet)
        bullets.add(bullet)
#角色陨石
class Rock(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image=pygame.Surface((30,30))
        self.image.fill((RED))
        self.rect=self.image.get_rect()

        self.rect.x=random.randrange(0,WIDTH-self.rect.width)
        self.rect.y=random.randrange(-100,-40)
        self.speedy=random.randrange(1,5)
        self.speedx=random.randrange(-5,5)

    def update(self):
        self.rect.y+=self.speedy
        self.rect.x+=self.speedx

        if self.rect.top>HEIGHT or self.rect.left>WIDTH or self.rect.right<0:
            self.rect.x=random.randrange(0,WIDTH-self.rect.width)
            self.rect.y=random.randrange(-100,-40)
            self.speedy=random.randrange(1,5)
            self.speedx=random.randrange(-5,5)

class Bullet(pygame.sprite.Sprite):
    def __init__(self,x,y):
        pygame.sprite.Sprite.__init__(self)
        self.image=pygame.Surface((10,20))
        self.image.fill((YELLOW))
        self.rect=self.image.get_rect()

        self.rect.x=x
        self.rect.y=y
        self.speedy=-7

    def update(self):
        self.rect.y+=self.speedy
        
        if self.rect.bottom<0:
            self.kill() 

all_sprites=pygame.sprite.Group()
rocks=pygame.sprite.Group()
bullets=pygame.sprite.Group()
player=Player()
all_sprites.add(player)

for i in range(10):
    rock=Rock()
    all_sprites.add(rock)
    rocks.add(rock)


run=True
while run:

    clock.tick(FPS)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run=False
    #更新角色
    all_sprites.update()
    rock_bullet_hit=pygame.sprite.groupcollide(rocks,bullets,True,True)
    for hit in rock_bullet_hit:
        r=Rock()
        all_sprites.add(r)
        rocks.add(r)
    rock_bullet_hit=pygame.sprite.spritecollide(player,rocks,False)
    if rock_bullet_hit:
        run=False
    #显示画面
    screen.fill((AQUA))
    all_sprites.draw(screen)
    pygame.display.update()
pygame.quit()