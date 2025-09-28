import re
from inspect import getsource

from algebra_parser_test import *
from binary_algebra_works.binary_algebra import compare_logic_tables, print_logic_table, colorize, \
    GREEN, RED


def parse_lambda_func(func):
    return re.findall(r"([a-zA-Z_]\w*)\s*=\s*lambda\s*(.*?)\s*:\s*(.*)", getsource(func))[0]


def translate_func(func, print_final_code=False):
    parsed = parse_lambda_func(func)

    translated = translate(parsed[2])

    if print_final_code:
        print(f"lambda {parsed[1]}: {translated}")

    return {"translated": translated, "args": parsed[1]}


def translate_lambda(func, print_final_code=False):
    parsed = translate_func(func, print_final_code)

    return eval(f"lambda {parsed['args']}: {parsed['translated']}")


if __name__ == '__main__':
    # func1 = lambda a, b, c: not (a or b and c)
    func1 = lambda a, b, c: (a or b) and (b or c)
    func2 = translate_lambda(func1, True)

    funcs = (func1, func2)
    res = compare_logic_tables(*funcs)

    print_logic_table(funcs, res[0], False, False)

    print()

    if res[1]:
        print(colorize("Переведённые функции полностью эквивалентны исходной", GREEN))
    else:
        print(colorize("Переведённые функции не эквивалентны исходной", RED))
