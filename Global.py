
variables = {}

draw_objects = {}

groubs = {}
cur_groub = None

line_num = 0

screen_size = [640,360]
background_color = [255, 255, 255]


def push_error(message: str):
    raise SyntaxError(message)