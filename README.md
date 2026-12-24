# Парадигмы и конструкции языков программирования

Стрижов Тимофей Владимирович · ИУ5-34Б · МГТУ им. Н. Э. Баумана · осень 2026

В каждой папке лежат код, редактируемый отчёт report.md и report.pdf.
Команды выполняются из соответствующей папки. Нужен Python 3.10+.

| Работа | Тема | Запуск |
|---|---|---|
| [ЛР1](Lab-1/report.pdf) | Биквадратное уравнение | `python3 procedural.py 1 -5 4`, аналогично oop.py и functional.py. Без аргументов — диалог. Тесты — `python3 -m unittest` |
| [ЛР2](Lab-2/report.pdf) | asyncio и пул процессов | `python3 main.py` |
| [ЛР3](Lab-3/report.pdf) | Генераторы, декораторы и вакансии | `python3 -m lab_python_fp.process_data` или добавить путь к JSON |
| [ЛР4](Lab-4/report.pdf) | Функции и списки F# | `dotnet fsi main.fsx` с .NET SDK |
| [ЛР5](Lab-5/report.pdf) | Тестирование Python | `python3 -m unittest -v`, затем в виртуальном окружении `python3 -m pip install -r requirements.txt` и `python3 -m behave` |
| [ЛР6](Lab-6/report.pdf) | Сортировка на Rust | `rustc main.rs && ./main`, тесты — `rustc --test main.rs -o checks && ./checks` |
| [РК1](RK-1/report.pdf) | Вариант 22, связи и запросы | `python3 main.py` |
| [РК2](RK-2/report.pdf) | Рефакторинг и 18 проверок | `python3 -m unittest -v` |

## Условия и допущения

[Программа 2026](https://github.com/ugapanyuk/courses_content/wiki/COURSE_PCPL_MAIN_2026/) задаёт для ЛР2 только тему. Выбран подсчёт простых чисел. ЛР5 и ЛР6 предварительные, как в [примере группы](https://github.com/tagooci/PCPL). Условия взяты из [предыдущей программы](https://github.com/ugapanyuk/courses_content/wiki/COURSE_PCPL_MAIN) — [тестирование](https://github.com/ugapanyuk/BKIT_2022/wiki/lab_python_test) и [Rust](https://github.com/ugapanyuk/BKIT_2022/wiki/lab_rust).

Условия [ЛР1](https://github.com/ugapanyuk/BKIT_2022/wiki/lab_python_intro), [ЛР3](https://github.com/ugapanyuk/BKIT_2022/wiki/lab_python_fp), [ЛР4](https://github.com/ugapanyuk/courses_content/wiki/F_sharp_base). В ЛР3 сохранено поле job-name всех 4635 записей [исходного файла](https://github.com/ugapanyuk/BKIT_2021/blob/main/notebooks/fp/files/data_light.json) в исходном порядке.

[РК1](https://github.com/ugapanyuk/courses_current/blob/main/python/rk/pcpl/pcpl_rk_1.pdf) и [РК2](https://github.com/ugapanyuk/courses_current/blob/main/python/rk/pcpl/pcpl_rk_2.pdf). Номер определяет пару классов «Библиотека — Язык программирования». Для выбора запросов передайте кириллическую букву, например `python3 main.py Г`. Без параметров выполняются А, Б, В, Г, Д, Е. Слову «отдел» соответствует «язык», зарплате — число модулей. Для начальной А учитываются кириллица и латиница.
