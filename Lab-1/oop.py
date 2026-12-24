from dataclasses import dataclass
from math import sqrt, copysign
from console import run


@dataclass
class Equation:
    a: float
    b: float
    c: float

    @property
    def discriminant(self):
        if self.a:
            return self.b**2 - 4*self.a*self.c

    def squares(self):
        d = self.discriminant
        if d is None:
            return [-self.c/self.b] if self.b else []
        if d < 0:
            return []
        if d == 0:
            return [-self.b/(2*self.a)]
        q = -(self.b + copysign(sqrt(d), self.b))/2
        return [q/self.a, self.c/q]

    def solve(self):
        if self.a == self.b == self.c == 0:
            return None, None
        roots = {s*sqrt(abs(t)) for t in self.squares()
                 if t >= 0 for s in (1, -1)}
        return self.discriminant, roots


if __name__ == "__main__":
    run(lambda a, b, c: Equation(a, b, c).solve())
