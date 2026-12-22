from .models import Part, Supplier, Supply
from .queries import query_g1, query_g2, query_g3


def main():
    suppliers = [
        Supplier(1, "Вектор"), Supplier(2, "Атлас"), Supplier(3, "Аргон")
    ]
    parts = [
        Part(10, "Вал", 950, 2), Part(20, "Гайка", 15, 1),
        Part(30, "Шестерня", 720, 3), Part(40, "Втулка", 230, 2)
    ]
    supplies = [
        Supply(2, 10), Supply(1, 20), Supply(3, 30),
        Supply(2, 40), Supply(1, 40)
    ]

    print("Г1. Основные поставщики на А")
    for name, items in query_g1(suppliers, parts).items():
        print(name, "—", ", ".join(items))
    print("Г2. Самая дорогая деталь у каждого поставщика")
    for name, price in query_g2(suppliers, parts):
        print(name, "—", price, "руб.")
    print("Г3. Все поставки")
    for part, supplier in query_g3(suppliers, parts, supplies):
        print(supplier, "—", part)


if __name__ == "__main__":
    main()
