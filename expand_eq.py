import string

import sympy

from binary_algebra_works.algebra_parser_test import translate
from binary_algebra_works.algebra_valid_checking import translate_func
from binary_algebra_works.expand_equal_expression import expand_equals

func = lambda a, b, c: a == b == c

func_info = translate_func(func)
func_args = func_info['args'].replace(" ", "").split(",")

new_func_prods = []

for arg_i in range(len(func_args) - 1):
    cur_arg = func_args[arg_i]
    next_arg = func_args[arg_i + 1]

    new_func_prods.append(f"({cur_arg} == {next_arg})")

reduced_func_body = ' and '.join(new_func_prods)

func_final_expr = translate(reduced_func_body)

expanded = str(sympy.expand(func_final_expr))
expanded = expanded.replace("**2", "")

simplified = sympy.simplify(expanded)

print(f"`{' == '.join(func_args)}` = `{simplified}`")

simplified_str = str(simplified).replace("*", "")[:-3]

vich = simplified_str.split(" - ")


def get_let_length(s):
    return len(''.join(sym for sym in s if sym in string.ascii_letters))


max_el = max([el for el in simplified_str.split(" ")], key=get_let_length)

max_len = get_let_length(max_el)

splitted = [[] for _ in range(max_len)]

for el_id, el in enumerate(vich):
    if " + " in el:
        pluses = el.split(" + ")

        if el_id != 0:
            splitted[get_let_length(pluses[0]) - 1].append(("-", pluses[0]))
        for plus in pluses[1 - (el_id == 0):]:
            splitted[get_let_length(plus) - 1].append(("+", plus))
    else:
        if el_id == 0:
            splitted[get_let_length(el) - 1].append(("+", el))
        else:
            splitted[get_let_length(el) - 1].append(("-", el))

new_expr_view = ""

splitted = [list(sorted(el, key=lambda x: x[1])) for el in splitted if el]

for els in splitted[::-1]:
    if get_let_length(els[0][1]) == max_len:
        for el_id, el in enumerate(els):
            if el_id == 0:
                new_expr_view += el[1]
            else:
                new_expr_view += f" {el[0]} {el[1]}"
    else:
        for el in els:
            new_expr_view += f" {el[0]} {el[1]}"

new_expr_view += "+ 1"

print(new_expr_view)
print(expand_equals(func_args))
