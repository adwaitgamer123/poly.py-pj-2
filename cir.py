import pygame
pygame.init()
screen_width = 500
screen_hight = 500
x = 30
y = 50 
sprite_width = 50
sprite_hight = 50
screen = pygame.display.set_mode((screen_width,screen_hight))
pygame.display.set_caption("Colour Changing Sprite")
clock = pygame.time.Clock()
colour = pygame.Color("white")
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
    click = pygame.key.get_pressed()
    if click[pygame.K_LEFT]:x = x - 3
    if click[pygame.K_RIGHT]:x = x + 3
    if click[pygame.K_UP]:y = y - 3
    if click[pygame.K_DOWN]:y = y + 3
    x = min(max(0,x),screen_width - sprite_width)
    y = min(max(0,y),screen_hight - sprite_hight) 
    if x == 0:
        colour = pygame.Color("blue")
    elif x == screen_width - sprite_width:
        colour = pygame.Color("yellow")
    elif y == screen_hight - sprite_hight:
        colour = pygame.Color("red")
    elif y == 0:
        colour = pygame.Color("orange")
    else:
        colour = pygame.Color("white")
    screen.fill((0,0,0))
    pygame.draw.rect(screen,colour,(x,y,sprite_width,sprite_hight))
    pygame.display.flip()
    clock.tick(90)

