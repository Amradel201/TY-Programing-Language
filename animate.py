
import Global
import pygame
import time
from Global import draw_objects, push_error


def lerp(start, end, t):
    return start + (end - start) * t

#region easing

def ease_in(t):
    return t * t


def ease_out(t):
    return t * (2 - t)


def ease_in_out(t):
    if t < 0.5:
        return 2 * t * t
    else:
        return -1 + (4 - 2 * t) * t


def ease_out_bounce(t):
    n1 = 7.5625
    d1 = 2.75
    
    if t < 1 / d1:
        return n1 * t * t
    elif t < 2 / d1:
        t -= 1.5 / d1
        return n1 * t * t + 0.75
    elif t < 2.5 / d1:
        t -= 2.25 / d1
        return n1 * t * t + 0.9375
    else:
        t -= 2.625 / d1
        return n1 * t * t + 0.984375


def ease_out_back(t):
    c1 = 1.70158
    c3 = c1 + 1
    t -= 1
    return 1 + c3 * (t ** 3) + c1 * (t ** 2)

#endregion

def move(name: str, dist: list, dur: float, easing_func=None):
    obg = draw_objects.get(name)
    start = []
    is_groub = False

    if not obg:
        obg = Global.groubs.get(name)
        is_groub = True

    if not is_groub:
        match obg[0]:
            case pygame.draw.aacircle:
                start = list(obg[1][1])
            case pygame.draw.rect | pygame.draw.ellipse:
                start = list(obg[1][1].center)
            case pygame.draw.aaline:
                line_start = obg[1][1]
                start = list(line_start)
            case pygame.draw.aalines:
                start = obg[1][2][0]
            case pygame.draw.polygon:
                start = obg[1][1][0]
            
    else:
        start = obg[0]
    
    
    to = [start[0]+dist[0],start[1]+dist[1]]


    move_to(name, to, dur, easing_func)


def move_to(name: str, to: list, dur: float, easing_func=None):
    obg = draw_objects.get(name)
    start = []
    is_rect = False
    is_lines = False
    is_polygon = False
    line_length = None
    is_groub = False

    if not obg:
        obg = Global.groubs.get(name)
        is_groub = True

    if not is_groub:
        match obg[0]:
            case pygame.draw.aacircle:
                start = list(obg[1][1])
            case pygame.draw.rect | pygame.draw.ellipse:
                start = list(obg[1][1].center)
                is_rect = True
            case pygame.draw.aaline:
                line_start = obg[1][1]
                line_end = obg[1][2]
                line_length = [line_end[0] - line_start[0], line_end[1] - line_start[1]]
                start = list(line_start)
            case pygame.draw.aalines:
                start = obg[1][2][0]
                is_lines = True
            case pygame.draw.polygon:
                start = obg[1][1][0]
                is_polygon = True
    else:
        start = obg[0]
    
    original_start = list(start)
    frame_num = int(30 * dur)
    
    
    easing_dict = {
        "ease_in": ease_in,
        "ease_out": ease_out,
        "ease_in_out": ease_in_out,
        "ease_out_bounce": ease_out_bounce,
        "ease_out_back": ease_out_back
    }
    
    
    active_easing = easing_dict.get(easing_func) if easing_func else None
    pre_center = original_start.copy()

    saved_val = [0,0]
    
    for frame in range(1, frame_num + 1):
        
        t = frame / frame_num
        
        
        if active_easing:
            t = active_easing(t)
        
        
            
        current_x = lerp(original_start[0], to[0], t)
        current_y = lerp(original_start[1], to[1], t)
        
        if is_groub:
            obg[0][0] += current_x-pre_center[0]
            obg[0][1] += current_y-pre_center[1]
        elif is_rect:
            obg[1][1].centerx += int(current_x-pre_center[0])
            obg[1][1].centery += int(current_y-pre_center[1])

            saved_val[0] = (current_x-pre_center[0]) - int(current_x-pre_center[0])
            saved_val[1] = (current_y-pre_center[1]) - int(current_y-pre_center[1])
        elif line_length:
            obg[1][1][0] += current_x - pre_center[0]
            obg[1][1][1] += current_y - pre_center[1]

            obg[1][2][0] += current_x - pre_center[0]
            obg[1][2][1] += current_y - pre_center[1]
        elif is_lines:
            for i in obg[1][2]:
                i[0] += current_x - pre_center[0]
                i[1] += current_y - pre_center[1]
        elif is_polygon:
            for i in obg[1][1]:
                i[0] += current_x - pre_center[0]
                i[1] += current_y - pre_center[1]
        else:
            obg[1][1][0] += current_x-pre_center[0]
            obg[1][1][1] += current_y-pre_center[1]
        
        pre_center = [current_x-saved_val[0],current_y-saved_val[1]]
        time.sleep(1/30)
