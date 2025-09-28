EQ_NOT_NUM = "True"

GREEN = "green"
RED = "red"
ORANGE = "orange"


def is_all_logical_equals(elements):
    values = [i if i == "R" else bool(i) for i in elements]

    for i in values:
        if i != values[0] and i != "R":
            return False
    return True


def is_all_numerical_equals(elements):
    for el in elements:
        if el == "R":
            continue
        if el != elements[0]:
            return False
    return True


def compare_logic_tables(*funcs) -> (list, bool):
    args_funcs = [func.__code__.co_argcount for func in funcs]
    assert args_funcs.count(args_funcs[0]) == len(args_funcs)

    table = []

    def generator_iter(num_args_l, *cur_vars):
        if num_args_l == 0:
            table.append((*[cur_vars, [int(func(*cur_vars)) for func in funcs]],))
        else:
            for i in range(2):
                generator_iter(num_args_l - 1, *[*cur_vars, i])

    generator_iter(args_funcs[0])
    return table, all([is_all_logical_equals(res_es) for _, res_es in table])


def format_ans(val):
    if val == "R":
        return val
    if isinstance(val, float):
        return int(val) if val % 1 == 0 else val
    if isinstance(val, bool):
        return val
    if isinstance(val, int):
        return val
    raise NotImplementedError


def print_colorized_bool(val):
    if val == EQ_NOT_NUM:
        return colorize(val, ORANGE)
    return colorize(format_ans(val), GREEN) if val != 0 or val == "R" else colorize(format_ans(val), RED)


def colorize(val, color):
    if color == GREEN:
        return f"\033[92m{val}\033[0m"
    if color == RED:
        return f"\033[91m{val}\033[0m"
    if color == ORANGE:
        return f"\033[93m{val}\033[0m"


def print_logic_table(funcs, table, print_eq=False, check_numerical_eq=True, custom_funcs_names=None,
                      custom_num_res=None):
    num_args = funcs[0].__code__.co_argcount
    args_name = funcs[0].__code__.co_varnames
    args_str = "xyzwabcdefgiklmnopqrstuv"

    args_formatted = "\t".join(args_name)

    if custom_funcs_names:
        funcs_formatted = "\t".join(custom_funcs_names)
    else:
        funcs_formatted = "f" if len(funcs) == 1 else "\t".join(f"f{i + 1}" for i in range(len(funcs)))

    print(f"{args_formatted}\t{funcs_formatted}\t\t{'EQ' if print_eq else ''}")

    for args_res, funcs_res in table:
        args_res_es = "\t".join(print_colorized_bool(i) for i in args_res)
        funcs_res_es = "\t".join(print_colorized_bool(i) for i in funcs_res)

        if print_eq:
            is_eq_logical = int(is_all_logical_equals(funcs_res))
            is_eq_numerical = is_all_numerical_equals(funcs_res)

            if is_eq_numerical or not check_numerical_eq:
                res_bool = print_colorized_bool(bool(is_eq_logical))
            else:
                if is_eq_logical:
                    res_bool = print_colorized_bool(EQ_NOT_NUM)
                else:
                    res_bool = print_colorized_bool(False)
            print(f"{args_res_es}\t{funcs_res_es}\t\t{res_bool}")
        else:
            print(f"{args_res_es}\t{funcs_res_es}")


if __name__ == '__main__':
    func1 = lambda a, b, c: (a or b) and (b or c)
    func2 = lambda a, b, c: ((a + b - a * b) * (b + c - b * c))
    func3 = lambda a, b, c: a * b ** 2 * c - 2 * a * b * c - a * b ** 2 - b ** 2 * c + a * c + a * b + b * c + b ** 2
    func4 = lambda a, b, c: -a * b * c + a * c + b

    funcs = (func1, func2, func3, func4)
    res = compare_logic_tables(*funcs)

    print_logic_table(funcs, res[0], True, False)

    print()
    if res[1]:
        print(colorize("Переведённая функция полностью эквивалентна исходной", GREEN))
    else:
        print(colorize("Переведённая функция не эквивалентна исходной", RED))
