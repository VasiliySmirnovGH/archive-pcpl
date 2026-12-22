def field(items, *args):
    if not args:
        raise ValueError("Укажите хотя бы одно поле")
    for item in items:
        if len(args) == 1:
            value = item.get(args[0])
            if value is not None:
                yield value
        else:
            row = {k: item[k] for k in args if item.get(k) is not None}
            if row:
                yield row


if __name__ == "__main__":
    goods = [{"title": "Ковёр", "price": 2000},
             {"title": "Диван", "price": None}, {}]
    print(list(field(goods, "title")))
    print(list(field(goods, "title", "price")))
