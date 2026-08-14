import Global
from Global import variables, draw_objects, push_error



def fix_text(text: str):
    if (text.startswith('"') and text.endswith('"')) or (text.startswith("'") and text.endswith("'")):
        return text[1:-1]
    else:
        if '[' in text:
            try:
                where = ""
                index = text[text.find("[")+1 : text.find("]")]
                index = int(index)
                name = text[0:text.find("[")]
                if name in variables:
                    where = variables
                elif name in draw_objects:
                    where = draw_objects
                else:
                    push_error(f"\n  line: {Global.line_num}\n  {name} is not defined in the current scope.")
                
                if not isinstance(where[name], list):
                    push_error(
                        f"\n  line: {Global.line_num}\n  {name} is not a list."
                    )

                return where[name][index]
            except ValueError:
                push_error(
                    f"\n  line: {Global.line_num}\n  invalid index, expected int."
                )
            except IndexError:
                push_error(
                    f"\n  line: {Global.line_num}\n  list index out of range."
                )
                
        if text in variables:
            return variables[text]
        elif text in draw_objects:
            return text
        elif text in Global.groubs:
            return text
        try:
            number = int(text)
            return number
        except Exception:
            try:
                number = float(text)
                return number
            except Exception:
                push_error(
                    f"\n  line: {Global.line_num}\n  {text} is not defined in the current scope."
                )



def process_parameters(text:str, is_var_value =False):
    if text.strip() in variables:
        return variables[text]
    if text.strip().startswith('[') and text.strip().endswith(']') and is_var_value:
        new_text = text.strip()[1:-1]
        if not '[' in new_text:
            text = new_text
    

    was_bracket = False
    in_bracket = 0
    #in_square_bracket = False
    #in_braces = False
    in_double_quotes = False
    in_single_quotes = False

    cur_word = ""

    sub_paras = []
    parameters = []

    for i in text:
        if (in_double_quotes and i != '"') or (in_single_quotes and i != "'"):
            cur_word += i
            continue
        
        match i:
            case ',':
                if was_bracket:
                    if in_bracket:
                        sub_paras[in_bracket-1].append(sub_paras[in_bracket])
                    else:
                        parameters.append(sub_paras[in_bracket])
                    sub_paras[in_bracket] = []
                    was_bracket = False
                elif in_bracket:
                    sub_paras[in_bracket-1].append(fix_text(cur_word))
                else:
                    parameters.append(fix_text(cur_word))
                cur_word = ""
            case ' ':
                pass
            case '"':
                cur_word += '"'
                if in_double_quotes:
                    in_double_quotes = False
                else:
                    in_double_quotes = True
            case "'":
                cur_word += "'"
                if in_single_quotes:
                    in_single_quotes = False
                else:
                    in_single_quotes = True
            case '[':
                in_bracket +=1
                if len(sub_paras) < in_bracket:
                    sub_paras.append([])
            case ']':
                if was_bracket:
                    sub_paras[in_bracket-1].append(sub_paras[in_bracket])
                    sub_paras[in_bracket] = []
                else:
                    sub_paras[in_bracket-1].append(fix_text(cur_word))
                in_bracket -=1
                if in_bracket<0:
                    push_error(f"\n  line: {Global.line_num}\n  unexpected closing bracket.")
                was_bracket = True
            case _:
                cur_word += i
    
    if was_bracket:
        if in_bracket:
            sub_paras[in_bracket-1].append(sub_paras[in_bracket])
        else:
            parameters.append(sub_paras[in_bracket])
        sub_paras[in_bracket] = []
        was_bracket = False
    else:
        parameters.append(fix_text(cur_word))
    
    if len(parameters) ==1 and is_var_value:
        return parameters[0]
    return parameters
               
