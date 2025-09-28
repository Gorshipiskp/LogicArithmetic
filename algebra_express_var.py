import sympy
from sympy import Intersection, Interval

from binary_algebra_works.algebra_check_expressing import check_validity_expressing
from binary_algebra_works.algebra_valid_checking import translate_func
from binary_algebra_works.binary_algebra import colorize, GREEN, RED

func1 = lambda a, b: a == b
func1_tr = translate_func(func1, False)
func1 = eval(f"lambda {func1_tr['args']}: {func1_tr['translated']}")

custom_body = ""

all_args = func1_tr['args'].split(", ") + ["f"]

to_express = "a"

all_args_free = all_args[:]
all_args_free.remove(to_express)

simplified = sympy.expand(func1_tr['translated'])
simplified = sympy.simplify(str(simplified).replace("**2", ""))

expressed = sympy.solve(f"{custom_body or simplified} - f", to_express)[0]

print(f"{to_express} = {expressed}")

func2 = sympy.lambdify(all_args_free, expressed)

if all_args_free.index("f") < len(all_args_free) - 1:
    all_args_free.remove("f")
    all_args_free.append("f")

func2_wrapper = lambda _: 0
exec(f"""
def func2_wrapper({', '.join(all_args_free)}):
    try:
        return func2({', '.join(all_args_free)})
    except ZeroDivisionError:
        return 0
""")

domains = {var_s: sympy.calculus.util.continuous_domain(expressed, sympy.Symbol(var_s), sympy.S.Reals) for var_s in all_args_free}

bounded_domains = {
    var_s: Intersection(domains[var_s], Interval(0, 1)) for var_s in all_args_free
}

standard_excluded_values = []

for var_s, lim in bounded_domains.items():
    if 0 not in lim:
        standard_excluded_values.append({var_s: 0})
    if 1 not in lim:
        standard_excluded_values.append({var_s: 1})

result = check_validity_expressing(func1, func2_wrapper, standard_excluded_values, True, True)

print()
if result:
    print(colorize("Выражение переменной полностью соотвествует исходным значениям", GREEN))
else:
    print(colorize("Выражение переменной не соотвествует исходным значениям", RED))
