"""Ввод коэффициентов и обратная подстановка t = x²."""
import math
import sys


def read_number(name, value=None):
    while True:
        if value is None:
            value = input(f"{name} = ")
        try:
            number = float(value)
            if math.isfinite(number):
                return number
        except ValueError:
            pass
        print("Введите конечное действительное число.")
        value = None


def coefficients():
    args = sys.argv[1:4] + [None] * 3
    return tuple(read_number(k, v) for k, v in zip("ABC", args))


def roots(values):
    if values is None:
        return None  # тождество 0 = 0
    return sorted({sign * math.sqrt(t) if t else 0.0
                   for t in values if t >= 0 for sign in (-1, 1)})


def show(a, b, c, answer):
    if a:
        print(f"D = {b*b - 4*a*c:g}")
    if answer is None:
        print("Подходит любое действительное число")
    elif answer:
        print("Корни:", *(f"{x:.12g}" for x in answer))
    else:
        print("Действительных корней нет")
