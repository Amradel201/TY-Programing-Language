import pygame
import Global


def show_groubed_item(screen,item):
    g_pos = Global.groubs[item[3]][0]
    match item[0]:
        case pygame.draw.aacircle:
            center = list([g_pos[0] + item[1][1][0], g_pos[1] + item[1][1][1]])
            item[0](screen, item[1][0], center, item[1][2])
        case pygame.draw.rect | pygame.draw.ellipse:
            pos = list([g_pos[0] + item[1][1].center[0], g_pos[1] + item[1][1].center[1]])
            size = list(item[1][1].size)

            pos[0] -= size[0]/2
            pos[1] -= size[1]/2
            
            rect = pygame.Rect(*pos,*size)
            item[0](screen, item[1][0], rect)
        case pygame.draw.aaline:
            start_pos = list([g_pos[0] + item[1][1][0], g_pos[1] + item[1][1][1]])
            end_pos = list([g_pos[0] + item[1][2][0], g_pos[1] + item[1][2][1]])
            item[0](screen, item[1][0], start_pos, end_pos, item[1][3])
        case pygame.draw.aalines:
            points = [[g_pos[0] + item[1][2][i][0], g_pos[1] + item[1][2][i][1]] for i in range(len(item[1][2]))]

            item[0](screen, item[1][0], False, points)
        case pygame.draw.polygon:
            points = [[g_pos[0] + item[1][1][i][0], g_pos[1] + item[1][1][i][1]] for i in range(len(item[1][1]))]

            item[0](screen, item[1][0], points, item[1][2])
            



def start(things:list):

    pygame.init()
    screen = pygame.display.set_mode(Global.screen_size)

    running = True
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("sans",20)

    

    while running:
        screen.fill(Global.background_color)
        #test = font.render("hello",True,(0,0,0))
        
        for i in things:
            if things[i][2]:
                if things[i][3]:
                    show_groubed_item(screen,things[i])
                else:
                    things[i][0](screen,*things[i][1])
        

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        pygame.display.flip()
        clock.tick(30)

    
    pygame.quit()

def save_image(things:list, save_path):

    
    screen = pygame.Surface(Global.screen_size)

    
    
    #font = pygame.font.SysFont("sans",20)

    screen.fill(Global.background_color)
    for i in things:
        if things[i][2]:
            if things[i][3]:
                show_groubed_item(screen,things[i])
            else:
                things[i][0](screen,*things[i][1])

    pygame.image.save(screen, save_path)

