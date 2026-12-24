from math import sqrt, copysign
from console import run


def solve(a, b, c):
    # Замена t = x². Для a = 0 остаётся линейное уравнение.
    if not a:
        if not b:
            return None, None if not c else set()
        d, values = None, [-c / b]
    else:
        d = b*b - 4*a*c
        if d < 0:
            return d, set()
        if d == 0:
            values = [-b / (2*a)]
        else:
            q = -0.5 * (b + copysign(sqrt(d), b))
            values = [q/a, c/q]
    roots = set()
    for t in values:
        if t >= 0:
            roots.update([sqrt(abs(t)), -sqrt(abs(t))])
    return d, roots


if __name__ == "__main__":
    run(solve)
