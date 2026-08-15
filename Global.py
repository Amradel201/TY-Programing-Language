import pygame


def push_error(message: str):
    raise SyntaxError(message)



class Groub:
    def __init__(self,position:pygame.typing.Point):
        self.position = position
        self.children = {}
        self.visible = False
    
    def draw(self, surface:pygame.Surface):
        if not self.visible:
            return
        for i in self.children:
            self.children[i].draw(surface, self.position)


class Circle:
    def __init__(self, position:pygame.typing.Point, radius:float, color:pygame.typing.ColorLike = [0,0,0,255]):
        self.position = position
        self.radius = radius
        self.color = color
        self.visible = False
    
    def draw(self, surface:pygame.Surface, offest:list = [0,0]):
        if not self.visible:
            return
        pygame.draw.aacircle(surface, self.color, [x + y for x, y in zip(self.position, offest)], self.radius)


class Rect:
    def __init__(self, position:pygame.typing.Point, size:pygame.typing.Point, color:pygame.typing.ColorLike = [0,0,0,255]):
        self.position = position
        self.size = size
        self.color = color
        self.visible = False
    
    def draw(self, surface:pygame.Surface, offest:list = [0,0]):
        if not self.visible:
            return
        pygame.draw.rect(surface, self.color, pygame.Rect(*[x + y for x, y in zip(self.position, offest)], *self.size))


class Ellipse:
    def __init__(self, position:pygame.typing.Point, size:pygame.typing.Point, color:pygame.typing.ColorLike = [0,0,0,255]):
        self.position = position
        self.size = size
        self.color = color
        self.visible = False
    
    def draw(self, surface:pygame.Surface, offest:list = [0,0]):
        if not self.visible:
            return
        pygame.draw.ellipse(surface, self.color, pygame.Rect(*[x + y for x, y in zip(self.position, offest)], *self.size))


class Line:
    def __init__(self, start:pygame.typing.Point, end:pygame.typing.Point, width:int, color:pygame.typing.ColorLike = [0,0,0,255]):
        self.start = start
        self.end = end
        self.color = color
        self.width = width
        self.visible = False
    
    def draw(self, surface:pygame.Surface, offest:list = [0,0]):
        if not self.visible:
            return
        start = self.start if offest == [0,0] else [x + y for x, y in zip(self.start, offest)]
        end = self.end if offest == [0,0] else [x + y for x, y in zip(self.end, offest)]
        pygame.draw.aaline(surface, self.color, start, end, self.width)


class Lines:
    def __init__(self, points:list, color:pygame.typing.ColorLike = [0,0,0,255]):
        self.points = points
        self.color = color
        self.visible = False
    
    def draw(self, surface:pygame.Surface, offest:list = [0,0]):
        if not self.visible:
            return
        points = []
        if not offest == [0,0]:
            for i in self.points:
                points.append([x + y for x, y in zip(i, offest)])
        else:
            points = self.points
        pygame.draw.aalines(surface, self.color, False, points)


class Polygon:
    def __init__(self, points:list, width:int = 0, color:pygame.typing.ColorLike = [0,0,0,255]):
        self.points = points
        self.color = color
        self.width = width
        self.visible = False
    
    def draw(self, surface:pygame.Surface, offest:list = [0,0]):
        if not self.visible:
            return
        points = []
        if not offest == [0,0]:
            for i in self.points:
                points.append([x + y for x, y in zip(i, offest)])
        else:
            points = self.points
        pygame.draw.polygon(surface, self.color, points, self.width)














variables = {}

draw_objects = {}

groubs = {}

cur_groub:Groub  = None

line_num = 0

screen_size = [640,360]
background_color = [255, 255, 255]

