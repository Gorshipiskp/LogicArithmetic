import ast
from functools import reduce

from binary_algebra_works.expand_equal_expression import expand_equals

FUNC_VIEW = False
EXPERIMENTAL_GF2 = True

OP_TO_FUNC = {
    ast.And: '*',
    ast.Or: '+',
}


def not_(a):
    return -dv(a, a) + 1


def not_format(a: str):
    return f"(-{dv_format(a, a)} + 1)"


def dv_format(a: str, b: str):
    if a == b:
        return a
        # if a.count("+") == 0:
        #     return a

    return f"dv({a}, {b})"


def dv(a, b):
    if b == 0:
        return 0 if a == 0 else -999
    return a / b


def eq(a, b):
    if EXPERIMENTAL_GF2:
        return 2 * a * b - a - b + 1
    return a * b + dv(a * b, a * b) - dv(a, a) - dv(b, b) + 1


def eq_format(a: str, b: str):
    if EXPERIMENTAL_GF2:
        return f"(2 * {a} * {b} - {a} - {b} + 1)"
    return f"({a} * {b} + {dv_format(f'{a} * {b}', f'{a} * {b}')} - {dv_format(a, a)} - {dv_format(b, b)} + 1)"


def to_expr(node):
    if isinstance(node, ast.Name):
        return node.id
    elif isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not):
        return not_format(to_expr(node.operand))
    elif isinstance(node, ast.BoolOp):
        op = type(node.op)
        op_str = OP_TO_FUNC[op]
        parts = []

        for val in node.values:
            val_expr = to_expr(val)
            if isinstance(val, ast.BoolOp) and type(val.op) != op:
                val_expr = f'({val_expr})'
            parts.append(val_expr)

        if EXPERIMENTAL_GF2:
            if op_str == "+":
                return reduce(lambda a, b: f"({a} + {b} - {a} * {b})", parts)
        return f"({f' {op_str} '.join(parts)})"
    elif isinstance(node, ast.Compare):
        left = to_expr(node.left)
        right = to_expr(node.comparators[0])

        if isinstance(node.ops[0], ast.Eq):
            if EXPERIMENTAL_GF2:
                cur_eqs = [to_expr(node) for node in [node.left, *node.comparators]]
                exp = expand_equals([el if len(el) == 1 else f"({el})" for el in cur_eqs])

                return f"({exp})"
            return f"eq({left}, {right})" if FUNC_VIEW else eq_format(left, right)
        if isinstance(node.ops[0], ast.NotEq):
            return f"not_(eq({left}, {right}))" if FUNC_VIEW else not_format(eq_format(left, right))
        raise NotImplementedError(ast.dump(node))
    elif isinstance(node, ast.BinOp):
        left = to_expr(node.left)
        right = to_expr(node.right)

        if isinstance(node.op, ast.BitXor):
            return f"not_(eq({left}, {right}))" if FUNC_VIEW else not_format(eq_format(left, right))
        raise NotImplementedError(ast.dump(node))
    else:
        raise NotImplementedError(ast.dump(node))


def translate(expr: str) -> str:
    tree = ast.parse(expr, mode='eval')
    return to_expr(tree.body)
