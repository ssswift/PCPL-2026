from math import sqrt, copysign
from console import run


def expand(values):
    return {s*sqrt(abs(t)) for t in values if t >= 0 for s in (1, -1)}


def solve(a, b, c):
    match a, b, c:
        case 0, 0, 0:
            return None, None
        case 0, 0, _:
            return None, set()
        case 0, _, _:
            return None, expand([-c/b])
        case _:
            match b*b - 4*a*c:
                case d if d < 0:
                    return d, set()
                case 0:
                    return 0, expand([-b/(2*a)])
                case d:
                    q = -(b + copysign(sqrt(d), b))/2
                    return d, expand((q/a, c/q))


if __name__ == "__main__":
    run(solve)
