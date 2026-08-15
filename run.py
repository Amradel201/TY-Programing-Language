import pygame
import Global
from Global import draw_objects, groubs





def start():

    pygame.init()
    screen = pygame.display.set_mode(Global.screen_size)

    surface = pygame.Surface(Global.screen_size, pygame.SRCALPHA)

    running = True
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("sans",20)

    

    while running:
        screen.fill(Global.background_color)
        #test = font.render("hello",True,(0,0,0))
        
        for i in draw_objects:
            draw_objects[i].draw(surface)
            screen.blit(surface)
            surface.fill([0,0,0,0])
        for i in groubs:
            groubs[i].draw(surface)
            screen.blit(surface)
            surface.fill([0,0,0,0])
        
        

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        pygame.display.flip()
        clock.tick(30)

    
    pygame.quit()

def save_image(save_path):

    
    screen = pygame.Surface(Global.screen_size)

    
    
    #font = pygame.font.SysFont("sans",20)

    screen.fill(Global.background_color)
    surface = pygame.Surface(Global.screen_size, pygame.SRCALPHA)
    
    for i in draw_objects:
        draw_objects[i].draw(surface)
        screen.blit(surface)
        surface.fill([0,0,0,0])
    for i in groubs:
        groubs[i].draw(surface)
        screen.blit(surface)
        surface.fill([0,0,0,0])

    pygame.image.save(screen, save_path)

