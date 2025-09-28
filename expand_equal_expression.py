from itertools import combinations


def expand_equals(vars_list):
    n = len(vars_list)
    parts = []

    def group_string(group_terms, coef, group_sign):
        term_strs = []

        for term in group_terms:
            s = '*'.join(term)
            if coef != 1:
                s = f"{coef}*{s}"
            term_strs.append(s)

        group_expr = f" {'-' if group_sign < 0 else '+'} ".join(term_strs)

        return group_sign, group_expr

    groups = []
    if n % 2 == 0:
        m = n
        sign = 1
        combs = [tuple(vars_list)]
        groups.append((m, sign, group_string(combs, 2, sign)[1]))

        for m in range(n - 1, 0, -1):
            sign = 1 if ((n - m) % 2 == 0) else -1
            combs = list(combinations(vars_list, m))
            groups.append((m, sign, group_string(combs, 1, sign)[1]))
    else:
        for m in range(n - 1, 0, -1):
            sign = 1 if ((n - m + 1) % 2 == 0) else -1
            combs = list(combinations(vars_list, m))
            groups.append((m, sign, group_string(combs, 1, sign)[1]))

    expr_parts = []
    for idx, (m, sign, grp_expr) in enumerate(groups):
        if idx == 0:
            if sign < 0:
                part = f"-{grp_expr}"
            else:
                part = grp_expr
        else:
            if sign < 0:
                part = f" - {grp_expr}"
            else:
                part = f" + {grp_expr}"
        expr_parts.append(part)
    expr_parts.append(" + 1")

    final_expr = "".join(expr_parts)
    return final_expr
