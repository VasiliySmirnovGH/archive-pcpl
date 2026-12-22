from math import copysign, sqrt
from common import coefficients, roots, show


def squared_roots(a, b, c):
    match (a, b, c):
        case (0, 0, 0):
            return None
        case (0, 0, _):
            return ()
        case (0, _, _):
            return (-c / b,)
        case _:
            match b*b - 4*a*c:
                case d if d < 0:
                    return ()
                case 0:
                    return (-b / (2*a),)
                case d:
                    q = -0.5 * (b + copysign(sqrt(d), b))
                    return q / a, c / q


def solve(a, b, c):
    return roots(squared_roots(a, b, c))


if __name__ == "__main__":
    abc = coefficients()
    show(*abc, solve(*abc))
