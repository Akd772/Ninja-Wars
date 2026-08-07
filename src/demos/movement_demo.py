from pathlib import Path

import pygame


PROJECT_ROOT = Path(__file__).resolve().parents[2]
ASSETS_DIR = PROJECT_ROOT / "assets"
pygame.init()



win = pygame.display.set_mode((1200,675))



pygame.display.set_caption("YSRCP")
icon = pygame.image.load(ASSETS_DIR / 'ui' / 'icon.jpg')
pygame.display.set_icon(icon)

x = 10
y = 10
a = 10
vel = 10
rect_color = (0,0,0)


run = True

while run:

    pygame.time.delay(100)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False


    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT] and x > vel:
         x -= vel
    if keys[pygame.K_RIGHT] and x < 500-a:
        x += vel
    if keys[pygame.K_UP] and y > vel:
        y -= vel
    if keys[pygame.K_DOWN] and y < 500-a:
        y += vel

    
   


    if keys[pygame.K_RETURN]:
        if rect_color == (0,0,0):
            rect_color = (255,100,30)
        else:
            rect_color = (0,0,0)

    pygame.draw.rect(win,rect_color,(x,y,a,a))
    win.blit(icon, (0, 0))
    pygame.display.update()
    



pygame.quit()

    

                     

            
