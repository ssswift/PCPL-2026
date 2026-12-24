# ЛАБОРАТОРНАЯ РАБОТА № 2

МГТУ им. Н.Э. Баумана · Факультет ИУ · Кафедра ИУ5

Дисциплина «Парадигмы и конструкции языков программирования»

Стрижов Т.В. · ИУ5-34Б · 2026

[Отчёт с титульным листом](report.pdf) · [Исходный макет](report.html)

## Асинхронное и параллельное программирование


### Задание

Подсчитать простые числа от 1 до 1 000 000 последовательно и параллельно. Сравнить результаты и длительность вычислений.


### Последовательный режим

После исключения чётных чисел достаточно проверить нечётные делители до квадратного корня включительно. Функция count подсчитывает простые числа в полуинтервале [lo, hi).


### Асинхронный и параллельный режим

Цикл asyncio передаёт независимые отрезки четырём процессам. По мере завершения задач as_completed возвращает результаты, которые складываются в общий счётчик.


### Начало программы · main.py


```python
"""Подсчёт простых чисел в непересекающихся диапазонах [lo, hi)."""
import asyncio
from concurrent.futures import ProcessPoolExecutor
from math import isqrt
from time import perf_counter


def prime(n):
    if n < 2 or n % 2 == 0:
        return n == 2
    return all(n % k for k in range(3, isqrt(n)+1, 2))


def count(bounds):
    lo, hi = bounds
    return sum(map(prime, range(lo, hi)))
```

## Организация вычислений · main.py


```python
async def parallel(blocks):
    loop = asyncio.get_running_loop()
    with ProcessPoolExecutor(max_workers=4) as pool:
        tasks = [loop.run_in_executor(pool, count, block) for block in blocks]
        total = 0
        for future in asyncio.as_completed(tasks):
            total += await future
        return total


async def main():
    limit, step = 1_000_000, 50_000
    blocks = [(i, min(i+step, limit+1)) for i in range(1, limit+1, step)]
    start = perf_counter()
    first = sum(map(count, blocks))
    middle = perf_counter()
    second = await parallel(blocks)
    end = perf_counter()
    print(f"Последовательно: {first}, {middle-start:.3f} с")
    print(f"Четыре процесса: {second}, {end-middle:.3f} с")
    assert first == second == 78498
    print(f"Ускорение: {(middle-start)/(end-middle):.2f}")


if __name__ == "__main__":
    asyncio.run(main())
```

## Результаты измерения


```console
$ python3 main.py
Последовательно: 78498, 0.955 с
Четыре процесса: 78498, 0.333 с
Ускорение: 2.87
```

### Проверка

Двадцать блоков по 50 000 чисел покрывают весь диапазон без пропусков и пересечений. Оба способа дали 78 498 простых чисел. В программе это равенство проверяется утверждением assert.

Ускорение равно отношению времени последовательного запуска ко времени работы с пулом. В измеренном запуске 0,955 / 0,333 ≈ 2,87. Время подготовки процессов включено в расчёт.


### Вывод

Пул из четырёх процессов сократил время расчёта на 0,622 с. Конкретное ускорение зависит от загрузки процессора и размера блоков.

