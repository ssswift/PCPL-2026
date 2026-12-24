def field(items, *args):
    if not args:
        raise ValueError("Укажите хотя бы один ключ")
    for item in items:
        data = {k: item[k] for k in args if item.get(k) is not None}
        if data:
            yield data[args[0]] if len(args) == 1 else data


if __name__ == "__main__":
    rows = [dict(name="A", cost=0), dict(name="B"), dict(cost=None)]
    print(list(field(rows, "name")))
    print(list(field(rows, "name", "cost")))
