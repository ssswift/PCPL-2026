import sys
from catalog import languages, libraries, bindings


def queries(letter, languages, libraries, bindings):
    names = {l.id: l.name for l in languages}
    titles = {x.id: x.name for x in libraries}
    direct = [(x.name, names[x.language_id]) for x in libraries]
    many = [(titles[b.library_id], names[b.language_id]) for b in bindings]
    groups = {l.name: [x.modules for x in libraries if x.language_id == l.id]
              for l in languages}

    def by_language(pairs, condition):
        return {name: [x for x, y in pairs if y == name]
                for name in groups if condition(name)}

    def by_library(condition):
        return {x.name: [y for k, y in many if k == x.name]
                for x in libraries if condition(x.name)}

    def stats(fn):
        rows = [(k, fn(v)) for k, v in groups.items() if v]
        return sorted(rows, key=lambda row: row[1], reverse=True)

    def starts(s):
        return s.casefold().startswith(("а", "a"))

    def word(s):
        return "язык" in s.casefold().split()

    def ends(s):
        return s.casefold().endswith("ов")

    def mean(v):
        return sum(v) / len(v)

    match letter:
        case "А":
            return sorted(direct, key=lambda p: p[1]), stats(sum), by_language(many, word)
        case "Б":
            return sorted(direct), stats(len), by_library(ends)
        case "В":
            return [p for p in direct if starts(p[0])], stats(min), sorted(many)
        case "Г":
            return by_language(direct, starts), stats(max), sorted(many, key=lambda p: p[1])
        case "Д":
            return [p for p in direct if ends(p[0])], stats(mean), by_language(many, starts)
        case "Е":
            return by_language(direct, word), stats(lambda v: round(mean(v), 2)), by_library(starts)
        case _:
            raise ValueError(letter)


if __name__ == "__main__":
    for key in sys.argv[1:] or "АБВГДЕ":
        for i, result in enumerate(queries(key, languages, libraries, bindings), 1):
            print(f"{key}{i}", result)
