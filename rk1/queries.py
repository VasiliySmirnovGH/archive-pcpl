"""Запросы Г1–Г3. Данные передаются при вызове, ввода и вывода здесь нет."""
from operator import itemgetter


def query_g1(suppliers, parts):
    """Поставщики на А и детали, для которых они основные."""
    return {
        s.name: [p.name for p in parts if p.supplier_id == s.id]
        for s in suppliers if s.name.startswith("А")
    }


def query_g2(suppliers, parts):
    """Максимальные цены по убыванию. Для пустой группы максимум не определён."""
    maxima = {}
    for part in parts:
        key = part.supplier_id
        maxima[key] = max(part.price, maxima.get(key, part.price))
    rows = [(s.name, maxima[s.id]) for s in suppliers if s.id in maxima]
    return sorted(rows, key=itemgetter(1), reverse=True)


def query_g3(suppliers, parts, supplies):
    """Все пары по таблице связей в алфавитном порядке поставщиков."""
    names = {s.id: s.name for s in suppliers}
    items = {p.id: p.name for p in parts}
    rows = [(items[x.part_id], names[x.supplier_id]) for x in supplies]
    return sorted(rows, key=itemgetter(1))
