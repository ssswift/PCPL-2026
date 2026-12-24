from dataclasses import dataclass


@dataclass(frozen=True)
class Language:
    id: int
    name: str


@dataclass(frozen=True)
class Library:
    id: int
    name: str
    modules: int
    language_id: int


@dataclass(frozen=True)
class Binding:
    library_id: int
    language_id: int


# Учебные данные. Основной язык и поддерживаемые языки заданы отдельно.
languages = [Language(1, "Язык Python"), Language(2, "Ada"),
             Language(3, "Язык Rust")]
libraries = [Library(1, "Архив", 12, 2), Library(2, "Графов", 15, 1),
             Library(3, "Аналитика", 8, 1), Library(4, "Поток", 6, 3)]
bindings = [Binding(1, 2), Binding(2, 1), Binding(3, 1),
            Binding(4, 3), Binding(2, 3)]
