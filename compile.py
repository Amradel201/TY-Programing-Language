import argparse
import os
import threading
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "hide"
import time
import pygame

import run
import Global
from Global import variables, draw_objects, push_error, groubs
from parser import process_parameters, fix_text
from animate import move, move_to, animate_color

parser = argparse.ArgumentParser(description="A compiler for .ty files.")

parser.add_argument("file_path", type=str, help=".ty file path")
args = parser.parse_args()

file_path = args.file_path





def save_object(line:str):
    object_type = line[0:line.find(" ")]

    color = [0,0,0]
    
    if not "=" in line:
        push_error(
            f"\n   line: {Global.line_num}\n  missing value."
        )
    parts = line.replace(object_type+" ","",1).split("=")
    
    if not parts[1].strip():
        push_error(
            f"\n   line: {Global.line_num}\n   missing value"
        )
    if not Global.cur_groub:
        if parts[0].strip() in groubs or parts[0].strip() in draw_objects or parts[0].strip() in variables:
            push_error(
                f"\n   line: {Global.line_num}\n   vraiable {parts[0].strip()} already exists."
            )
    else:
        if parts[0].strip() in Global.cur_groub.children:
            push_error(
                f"\n   line: {Global.line_num}\n   vraiable {parts[0].strip()} already exists in this groub."
            )
    
    
    parameters = process_parameters(line[line.find("=")+1 :].strip(), True)

    obj = None
    
    
    match object_type:
        case 'line':
            if len(parameters) <3:
                push_error(f"\n  line: {Global.line_num}\n  not enough parameters for this type.")
            
            color = [0,0,0,255]

            if len(parameters) > 3:
                color = parameters[3]

            start = parameters[0]
            end = parameters[1]
            obj = Global.Line(
                start,
                end,
                parameters[2],
                color
            )
        case 'lines':
            if len(parameters) <1:
                push_error(f"\n  line: {Global.line_num}\n  not enough parameters for this type.")
            
            color = [0,0,0,255]

            if len(parameters) > 1:
                color = parameters[1]

            points = parameters[0]
            obj = Global.Lines(
                points,
                color
            )
        case 'polygon':
            if len(parameters) <2:
                push_error(f"\n  line: {Global.line_num}\n  not enough parameters for this type.")
            
            color = [0,0,0,255]

            if len(parameters) > 2:
                color = parameters[2]

            width = parameters[1]
            points = parameters[0]
            obj = Global.Polygon(
                points,
                width,
                color
            )
        case 'rect':
            if len(parameters) <2:
                push_error(f"\n  line: {Global.line_num}\n  not enough parameters for this type.")
            
            color = [0,0,0,255]

            if len(parameters) > 2:
                color = parameters[2]
            
            pos = parameters[0]
            size = parameters[1]
            pos[0] -= size[0]/2
            pos[1] -= size[1]/2
            
            obj = Global.Rect(
                pos,
                size,
                color
            )
        case 'ellipse':
            if len(parameters) <2:
                push_error(f"\n  line: {Global.line_num}\n  not enough parameters for this type.")
            
            color = [0,0,0,255]

            if len(parameters) > 2:
                color = parameters[2]
            
            pos = parameters[0]
            size = parameters[1]
            pos[0] -= size[0]/2
            pos[1] -= size[1]/2
            
            obj = Global.Ellipse(
                pos,
                size,
                color
            )
        case 'circle':
            if len(parameters) <2:
                push_error(f"\n  line: {Global.line_num}\n  not enough parameters for this type.")
            
            color = [0,0,0,255]

            if len(parameters) > 2:
                color = parameters[2]
            
            obj = Global.Circle(
                parameters[0],
                parameters[1],
                color
            )
    
    obj_name = parts[0].strip()
    if Global.cur_groub:
        obj.visible = True
        Global.cur_groub.children[obj_name] = obj
    else:
        draw_objects[obj_name] = obj
    
    
    




def run_method(words:list[str], line:str):
    method = words[0].split('(')[0]
    in_method = line[line.find('(')+1:line.rfind(')')]
    
    parameters = []
    if in_method:
        parameters = process_parameters(in_method)
    
    
    match method:
        case "pr":
            if len(parameters) <1:
                push_error(
                    f"\n  line: {Global.line_num}\n  not enough parameters for this method."
                )
            for i in range(len(parameters)):
                if i == len(parameters)-1:
                    print(parameters[i])
                else:
                    print(parameters[i], end="")
            
        case "set_screen_size":
            if len(parameters) <1:
                push_error(
                    f"\n  line: {Global.line_num}\n  not enough parameters for this method."
                )
            size = parameters[0]
            if not isinstance(size, list):
                push_error(f"\n   line: {Global.line_num}\n   size most be a list.")
            
            if len(size) != 2:
                push_error(f"\n   line: {Global.line_num}\n   size most be two int list.")
            Global.screen_size = size

        case "set_background":
            if len(parameters) <1:
                push_error(
                    f"\n  line: {Global.line_num}\n  not enough parameters for this method."
                )
            color = parameters[0]
            if not isinstance(color, list):
                push_error(f"\n   line: {Global.line_num}\n   color most be a list.")
            
            if len(color) != 3:
                push_error(f"\n   line: {Global.line_num}\n   color most be three numbers list.")
            
            if len(parameters) >1:
                thread = threading.Thread(target=animate_color, args=[Global.background_color, color, parameters[1]])

                thread.start()
            else:
                Global.background_color = color

        case "set_color":
            if len(parameters) <2:
                push_error(
                    f"\n  line: {Global.line_num}\n  not enough parameters for this method."
                )
            if not parameters[0] in draw_objects:
                push_error(f"\n  line: {Global.line_num}\n  first parameter for this method has to be an object.")
            obj = draw_objects[parameters[0]]
            color = parameters[1]
            if not isinstance(color, list):
                push_error(f"\n   line: {Global.line_num}\n   color most be a list.")
            
            if len(color) != 3:
                push_error(f"\n   line: {Global.line_num}\n   color most be three numbers list.")
            
            if len(parameters) >2:
                thread = threading.Thread(target=animate_color, args=[obj.color, color, parameters[2]])

                thread.start()
            else:
                obj.color = color
        
        case "show":
            if len(parameters) <1:
                push_error(
                    f"\n  line: {Global.line_num}\n  not enough parameters for this method."
                )

            for obj in parameters:
                if not obj in draw_objects:
                    if not obj in groubs:
                        push_error(f"\n  line: {Global.line_num}\n  first parameter for this method has to be an object or a groub.")
                    groubs[obj].visible = True
                    return
                
                draw_objects[obj].visible = True
            
        case "show_all":
            for i in draw_objects:
                draw_objects[i].visible = True
            for i in groubs:
                groubs[i].visible = True
        
        case "hide":
            if len(parameters) <1:
                push_error(
                    f"\n  line: {Global.line_num}\n  not enough parameters for this method."
                )
            for obj in parameters:
                if not obj in draw_objects:
                    if not obj in groubs:
                        push_error(f"\n  line: {Global.line_num}\n  first parameter for this method has to be an object or a groub.")
                    groubs[obj].visible = True
                    return

                
                draw_objects[obj].visible = False
            
        case "hide_all":
            for i in draw_objects:
                draw_objects[i].visible = False
            for i in groubs:
                groubs[i].visible = False
            
        case "save_image":
            if len(parameters) <1:
                push_error(
                    f"\n  line: {Global.line_num}\n  not enough parameters for this method."
                )
            if not type(parameters[0]) is str:
                push_error(
                    f"\n  line: {Global.line_num}\n  parameter 1 expected string but got {type(parameters[0])} instead."
                )
            run.save_image(parameters[0])
        
        case "wait":
            if len(parameters) <1:
                push_error(
                    f"\n  line: {Global.line_num}\n  not enough parameters for this method."
                )
            time.sleep(parameters[0])
        
        case "move":
            if len(parameters) <3:
                push_error(
                    f"\n  line: {Global.line_num}\n  not enough parameters for this method."
                )
            obj = None
            if parameters[0] in draw_objects:
                obj = draw_objects[parameters[0]]
            else:
                if not parameters[0] in groubs:
                    push_error(f"\n  line: {Global.line_num}\n  first parameter for this method has to be an object or a groub.")
                obj = groubs[parameters[0]]
            
            ease = None
            if len(parameters) > 3:
                ease = parameters[3]

            thread = threading.Thread(target=move, args=[obj, parameters[1], parameters[2],ease])

            thread.start()
        
        
        case "move_to":
            if len(parameters) <3:
                push_error(
                    f"\n  line: {Global.line_num}\n  not enough parameters for this method."
                )
            obj = None
            if parameters[0] in draw_objects:
                obj = draw_objects[parameters[0]]
            else:
                if not parameters[0] in groubs:
                    push_error(f"\n  line: {Global.line_num}\n  first parameter for this method has to be an object or a groub.")
                obj = groubs[parameters[0]]
            
            ease = None
            if len(parameters) > 3:
                ease = parameters[3]
            
            thread = threading.Thread(target=move_to, args=[obj, parameters[1], parameters[2],ease])

            thread.start()
        


        case "run":
            thread = threading.Thread(target=run.start)

            thread.start()

with open(file_path,'r',encoding='utf-8') as f:
    lines : list[str] = f.readlines()
    
    for line in lines:
        Global.line_num += 1
        if line.startswith('#'):
            continue
        if line.startswith('    '):
            line = line.replace("    ", "")
        words = line.split()
        if not words:
            continue
        
        
        if '(' in words[0]:
            
            run_method(words, line)
        elif words[0]== "var":
            if not "=" in line:
                push_error(
                    f"\n   line: {Global.line_num}\n  missing value."
                )
            parts = line.replace("var ","").split("=")
            if not parts[1].strip():
                push_error(
                    f"\n   line: {Global.line_num}\n   missing value."
                )
            if parts[0].strip() in groubs or parts[0].strip() in draw_objects or parts[0].strip() in variables:
                push_error(
                    f"\n   line: {Global.line_num}\n   vraiable {parts[0].strip()} already exists."
                )
            fixed_value = process_parameters(line[line.find("=")+1 :].strip(), True)
            saving_value = fixed_value
            variables[parts[0].strip()] = saving_value
        
        
        elif words[0] in ["circle","rect","ellipse","line","lines",'polygon']:
           save_object(line)
        
        
        elif words[0] == "groub":
            if len(words) <3:
                push_error(f"\n   line: {Global.line_num}\n   missing groub name or position.")
            

            if words[1] in groubs or words[1] in draw_objects or words[1] in variables:
                push_error(f"\n   line: {Global.line_num}\n   groub name most be unique.")
            
            pos = process_parameters(line.replace("groub "+words[1]+" " , ""), True)

            if not isinstance(pos, list):
                push_error(f"\n   line: {Global.line_num}\n   position most be a list.")
            
            if len(pos) != 2:
                push_error(f"\n   line: {Global.line_num}\n   position most be a two values list.")
            
            groubs[words[1]] = Global.Groub(pos)
            Global.cur_groub = groubs[words[1]]
            
        elif words[0] == "endgroub":
            Global.cur_groub = None

        elif "=" in line:
            parts = line.split("=")
            if not parts[1].strip():
                push_error(
                    f"\n   line: {Global.line_num}\n   missing value"
                )
            fixed_value = process_parameters(line[line.find("=")+1 :].strip(), True)
            saving_value = fixed_value
            variables[parts[0].strip()] = saving_value
                
        


