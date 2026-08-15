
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

def move(obj: str, dist: list, dur: float, easing_func=None):
    point = obj.position
    to = [point[0]+dist[0],point[1]+dist[1]]

    animate_point(point, to, dur, easing_func)


def move_to(obj, to: list, dur: float, easing_func=None):
    point = obj.position
    animate_point(point, to, dur, easing_func)
    
def animate_point(point, to, dur, easing_func):
    
    frame_num = int(30 * dur)
    
    easing_dict = {
        "ease_in": ease_in,
        "ease_out": ease_out,
        "ease_in_out": ease_in_out,
        "ease_out_bounce": ease_out_bounce,
        "ease_out_back": ease_out_back
    }
    
    active_easing = easing_dict.get(easing_func) if easing_func else None
    
    
    for frame in range(1, frame_num + 1):
        
        t = frame / frame_num
        
        
        if active_easing:
            t = active_easing(t)
        
        current_x = lerp(point[0], to[0], t)
        current_y = lerp(point[1], to[1], t)
        
        point[0] = current_x
        point[1] = current_y
        time.sleep(1/30)



def animate_color(varible, color, dur):
    if not dur:
        varible[0] = color[0]
        varible[1] = color[1]
        varible[2] = color[2]
        return
    frames = int(30 * dur)

    step = [(color[0]-varible[0])/frames, (color[1]-varible[1])/frames, (color[2]-varible[2])/frames]
    
    for i in range(frames):
        varible[0] +=step[0]
        varible[1] +=step[1]
        varible[2] +=step[2]
        time.sleep(1/30)
    varible = color