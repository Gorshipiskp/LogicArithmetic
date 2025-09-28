from binary_algebra_works.algebra_parser_test import dv
from binary_algebra_works.algebra_valid_checking import translate_lambda
from binary_algebra_works.binary_algebra import compare_logic_tables, print_logic_table, colorize, GREEN, RED, \
    is_all_numerical_equals


def check_validity_expressing(func_orig, func_expressing, var_non_mean=None, print_table_orig=False,
                              print_table_compare=False):
    if var_non_mean is None:
        var_non_mean = []

    funcs = (func_orig,)

    table = compare_logic_tables(*funcs)[0]

    if print_table_orig:
        print_logic_table((func_orig,), table, False, False)

    args_names_orig = func_orig.__code__.co_varnames
    args_names_expr = func_expressing.__code__.co_varnames

    if "f" in args_names_orig:
        raise Exception("'f' is reserved name, rename argument in func_orig")

    if args_names_expr[-1] != "f":
        raise Exception(
            "'f' must be in last argument position in func_expressing (wrong: `lambda x, f, y)`; "
            "correct: `lambda x, y, f`")

    table_v = []

    for case_args, (case_func, *_) in table:
        new_case = {}
        values = [*case_args, case_func]

        for val_index, val_name in enumerate([*args_names_orig, "f"]):
            new_case[val_name] = values[val_index]

        table_v.append(new_case)

    var_to_find = set(args_names_orig) - set(func_expressing.__code__.co_varnames)

    if not var_to_find:
        raise Exception(
            "No variable to find in func_expressing, maybe some argument already has this name in func_expressing")

    var_to_find = list(var_to_find)[0]

    expr_var_cases = []

    for case in table_v:
        for case_non_mean in var_non_mean:
            for key, val in case_non_mean.items():
                if key.endswith("_e"):
                    continue

                exclude = case.get(f"{key}_e", False)

                if exclude:
                    if case.get(key, None) == val:
                        break
                else:
                    if case.get(key, None) != val:
                        break
            else:
                break
        else:
            expr_var_cases.append(func_expressing(**{key: val for key, val in case.items() if key != var_to_find}))
            continue
        expr_var_cases.append("R")

    var_to_find_index = args_names_orig.index(var_to_find)

    orig_var_cases = [case_args[var_to_find_index] for case_args, (case_func, *_) in table]

    if print_table_compare:
        table_to_print = []

        for case_index, (case_orig, case_expr) in enumerate(zip(table_v, expr_var_cases)):
            new_case_args = []
            new_case_results = []

            for val_name, val_val in case_orig.items():
                if val_name == var_to_find:
                    new_case_results.append(val_val)
                else:
                    new_case_args.append(val_val)

            new_case_results.append(expr_var_cases[case_index])

            table_to_print.append((new_case_args, new_case_results))

        print()
        print_logic_table((func_expressing,), table_to_print, True, True,
                          custom_funcs_names=[f"{var_to_find}1", f"{var_to_find}2"])

    return all([is_all_numerical_equals([orig, expr]) for orig, expr in zip(orig_var_cases, expr_var_cases)])


if __name__ == "__main__":
    func = lambda a, b, c: a == b == c
    func = translate_lambda(func, False)

    func_expr = lambda b, c, f: dv(
        f + 2 * b * c - b - c,
        (2 * b - 1) * (2 * c - 1),
    )

    result = check_validity_expressing(func, func_expr, [
    ], True, True)

    print()
    if result:
        print(colorize("Выражение переменной полностью соотвествует исходным значениям", GREEN))
    else:
        print(colorize("Выражение переменной не соотвествует исходным значениям", RED))
