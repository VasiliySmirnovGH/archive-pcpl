from common import coefficients, roots, show
from math import copysign, sqrt


def solve(a, b, c):
    if a == 0:
        if b == 0:
            return None if c == 0 else []
        return roots([-c / b])
    d = b*b - 4*a*c
    if d < 0:
        return []
    if d == 0:
        return roots([-b / (2*a)])
    # Второй корень получаем по теореме Виета без вычитания близких чисел.
    q = -0.5 * (b + copysign(sqrt(d), b))
    return roots([q / a, c / q])


if __name__ == "__main__":
    abc = coefficients()
    show(*abc, solve(*abc))
