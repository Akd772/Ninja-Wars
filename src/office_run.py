from pathlib import Path

import pygame


PROJECT_ROOT = Path(__file__).resolve().parents[1]
ASSETS_DIR = PROJECT_ROOT / "assets"


def load_image(*path_parts):
  
    return pygame.image.load(ASSETS_DIR.joinpath(*path_parts))


pygame.init()
 


win = pygame.display.set_mode((1000,588))
icon = [load_image('background', 'parallax-mountain-bg.png'),load_image('background', 'parallax-mountain-montain-far.png'),load_image('background', 'parallax-mountain-mountains.png'),load_image('background', 'parallax-mountain-trees.png'),load_image('background', 'parallax-mountain-foreground-trees.png')]
width = icon[0].get_width()
print(width)
scroll = 0


pygame.display.set_caption("NINJA")


Run_Right = [load_image('player', 'run', 'right', f'Run_{number}.png') for number in range(1, 13)]
Run_Left = [load_image('player', 'run', 'left', f'Run_{number}.png') for number in range(1, 13)]
stand_r = load_image('player', 'idle', 'Idle_000.png')
stand_l = load_image('player', 'idle', 'idle_l.png')
attack_1 = [load_image('player', 'attacks', 'attack_1', 'right', f'Attack_{number:03}.png') for number in range(16)]
attack_1l = [load_image('player', 'attacks', 'attack_1', 'left', f'Attack_{number:03}.png') for number in range(16)]
attack_2 = [load_image('player', 'attacks', 'attack_2', 'right', f'Attack_{number:03}.png') for number in range(21)]
throw_knife = [load_image('player', 'attacks', 'knife_throw', 'right', f'Shoot_{number:03}.png') for number in range(11)]
throw_knifel = [load_image('player', 'attacks', 'knife_throw', 'left', f'Shoot_{number:03}.png') for number in range(11)]
clock = pygame.time.Clock()

class Player(object):
    def __init__(self,x,y):
        self.x = x
        self.y = y
        self.vel = 1
        self.left = False
        self.right = False
        self.attack1 = False
        self.attack2 = False
        self.count = 0
        self.a_count = 0
        self.b_count = 0
        self.throw = False
        self.t_count = 0
        self.face = True
       
        
        
    def draw(self,win):
        if self.count + 1 >= 12:
            self.count = 0
        
        if self.right or self.left:
            if self.right and self.face:
                win.blit(Run_Right[self.count//1],(self.x,self.y))
                self.count += 1
                self.right = False

            elif self.left and not self.face:
                win.blit(Run_Left[self.count//1],(self.x,self.y))
                self.count += 1
                self.left = False

                
                
        elif self.a_count + 1 >= 15:
            self.a_count = 0
        elif self.b_count + 1 >= 20:
            self.b_count = 0
        elif self.t_count + 1  >= 10:
            self.t_count = 0
        elif self.throw:
            if self.face:
                win.blit(throw_knife[self.t_count//1],(self.x-5,self.y-10))
                self.t_count += 1
                self.throw = False

            else:
                win.blit(throw_knifel[self.t_count//1],(self.x-20,self.y-10))
                self.t_count += 1
                self.throw = False
                
            
        elif self.attack1 or self.attack2:
            if self.attack1:
                if self.face:
                    win.blit(attack_1[self.a_count//1],(self.x-10,self.y))
                    self.a_count += 1
                    self.attack1 = False
                    
                elif not self.face:
                    win.blit(attack_1l[self.a_count//1],(self.x-20,self.y))
                    self.a_count += 1
                    self.attack1 = False
                    
                    
            else:
                win.blit(attack_2[self.b_count//1],(self.x,self.y-20))
                self.b_count += 1
                self.attack2 = False
                self.right = False
            
            
           
        else:
            if self.face == True:
                win.blit(stand_r,(self.x,self.y))
            elif self.face == False:
                win.blit(stand_l,(self.x,self.y))
        self.hitbox = (self.x,self.y,64,64)
        pygame.draw.rect(win,(255,0,0),self.hitbox,2)

class Enemy(object):
        bad = load_image('enemies', 'warrior', 'warr.png')
        def __init__(self,ex,ey):
            self.ex = ex
            self.ey = ey
            self.e_move = True
            self.e_vel = 1
            
        def draw(self,win):
            
            if self.e_move:
                self.ex -=  self.e_vel

            if self.ex == hero.x + 122:
                self.e_move = False
                
                
            win.blit(self.bad,(self.ex+scroll,self.ey))
            self.hitbox = (self.ex+scroll,self.ey,64,64)
            pygame.draw.rect(win,(255,0,0),self.hitbox,2)
            
            
        
class Shoot(object):
        
        def __init__(self):
            self.x = hero.x
            self.y = hero.y
            self.throw = False
            self.vel = 30
            

        def draw(self,win):
            if self.throw and hero.face == True:
                               

                self.hitbox = (self.x,self.y,42,22)
                pygame.draw.rect(win,(255,0,0),self.hitbox,2)
                win.blit(load_image('weapons', 'knife', 'knife.png'),(self.x,hero.y))
                self.x += self.vel

            elif self.throw and hero.face == False:
                self.hitbox = (self.x,self.y,42,22)
                pygame.draw.rect(win,(255,0,0),self.hitbox,2)
                win.blit(load_image('weapons', 'knife', 'knife_l.png'),(self.x,hero.y))
                self.x += self.vel*-1

                    
            if self.x > 1000 or self.x < 0:
                self.x = hero.x
                self.throw = False

                
            
                
def WindRef():
    for k in range(10):
        speed = 0.05
        for i in range(0,5):
            win.blit(icon[i],((k*width) + scroll * speed,0))
            speed += 0.3
    hero.draw(win)
    warrior.draw(win)
    projectile.draw(win)
    
    pygame.display.update()
    

run = True
hero = Player(600,520)
warrior = Enemy(600,520)
projectile = Shoot()
win.blit(stand_r,(hero.x,hero.y))
while run:

    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False


    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT] and hero.x > 300:
        scroll += 5
        hero.x -= hero.vel
        hero.left = True
        hero.right = False
        hero.face = False
       
        
    if keys[pygame.K_RIGHT]:
        scroll -= 5
        hero.x += hero.vel
        hero.right = True
        hero.left = False
        hero.face = True
        
        

    if keys[pygame.K_f]:

        hero.attack1 = True

    if keys[pygame.K_g]:

        hero.attack2 = True

    if keys[pygame.K_SPACE]:

        hero.throw = True
        projectile.throw = True

    if keys[pygame.K_UP]:
        pass


      
    

    WindRef()
        
   
    

pygame.quit()

    

                     

            
