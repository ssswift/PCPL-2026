# Лабораторная работа №2

МГТУ им. Н. Э. Баумана · Кафедра ИУ5

Парадигмы и конструкции языков программирования

**Асинхронное и параллельное программирование**

Стрижов Тимофей Владимирович · ИУ5-34Б · Москва, 2026

## Задание и способ решения

Подсчитать простые числа от 1 до 1 000 000. Проверка делителей заканчивается на квадратном корне. Последовательный вариант и пул из четырёх процессов обрабатывают 20 одинаковых блоков. Цикл asyncio собирает результаты по мере готовности. В измерение входит запуск процессов.

## main.py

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

## Результаты выполнения

```console
$ python3 main.py
Последовательно: 78498, 0.955 с
Четыре процесса: 78498, 0.333 с
Ускорение: 2.87
```
