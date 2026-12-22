from dataclasses import dataclass
from math import copysign, sqrt
from common import coefficients, roots, show


@dataclass(frozen=True)
class Biquadratic:
    a: float
    b: float
    c: float

    @property
    def discriminant(self):
        return self.b**2 - 4*self.a*self.c

    def solve(self):
        if not self.a:
            if self.b:
                return roots([-self.c / self.b])
            return [] if self.c else None
        d = self.discriminant
        if d < 0:
            return []
        if d == 0:
            return roots([-self.b / (2*self.a)])
        q = -(self.b + copysign(sqrt(d), self.b)) / 2
        return roots([q / self.a, self.c / q])


if __name__ == "__main__":
    equation = Biquadratic(*coefficients())
    show(equation.a, equation.b, equation.c, equation.solve())
