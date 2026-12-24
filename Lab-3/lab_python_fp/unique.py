class Unique:
    def __init__(self, items, **kwargs):
        self.items = iter(items)
        self.ignore = kwargs.get("ignore_case", False)
        self.seen = set()

    def __iter__(self):
        return self

    def __next__(self):
        for x in self.items:
            key = x.casefold() if self.ignore and isinstance(x, str) else x
            if key not in self.seen:
                self.seen.add(key)
                return x
        raise StopIteration


if __name__ == "__main__":
    data = ["A", "a", "B", "A", 1, 1]
    print(list(Unique(data)))
    print(list(Unique(iter(data), ignore_case=True)))
