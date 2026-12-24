# ЛАБОРАТОРНАЯ РАБОТА № 6

МГТУ им. Н.Э. Баумана · Факультет ИУ · Кафедра ИУ5

Дисциплина «Парадигмы и конструкции языков программирования»

Стрижов Т.В. · ИУ5-34Б · 2026

[Отчёт с титульным листом](report.pdf) · [Исходный макет](report.html)

## Сортировка по модулю на языке Rust


### Задание

Реализовать на Rust задачу сортировки из ЛР3, написать макрос для создания вектора и проверить функцию модульными тестами.


### Алгоритм

Ключ Reverse задаёт порядок по убыванию модуля. Метод unsigned_abs возвращает беззнаковое значение и корректно обрабатывает i32::MIN. Устойчивая сортировка сохраняет взаимный порядок чисел с равными модулями.


### Программа · main.rs


```rust
use std::cmp::Reverse;

macro_rules! numbers {
    ($($n:expr),* $(,)?) => { vec![$($n as i32),*] };
}

fn sort_abs(values: &mut [i32]) {
    values.sort_by_key(|x| Reverse(x.unsigned_abs()));
}

fn main() {
    let mut xs = numbers![4, -30, 30, 100, -100, 123, 1, 0, -1, -4];
    sort_abs(&mut xs);
    println!("{:?}", xs);
}
```

```console
[123, 100, -100, -30, 30, 4, -4, 1, -1, 0]
```

## Модульные тесты · main.rs


```rust
#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn mixed() {
        let mut xs = numbers![1, -4, 0, 3];
        sort_abs(&mut xs);
        assert_eq!(xs, [-4, 3, 1, 0]);
    }

    #[test]
    fn stable() {
        let mut xs = numbers![2, -3, 3, -2];
        sort_abs(&mut xs);
        assert_eq!(xs, [-3, 3, 2, -2]);
    }

    #[test]
    fn empty() {
        let mut xs: Vec<i32> = numbers![];
        sort_abs(&mut xs);
        assert!(xs.is_empty());
    }

    #[test]
    fn boundary() {
        let mut xs = numbers![i32::MAX, i32::MIN];
        sort_abs(&mut xs);
        assert_eq!(xs, [i32::MIN, i32::MAX]);
    }
}
```

```console
running 4 tests
test tests::boundary ... ok
test tests::empty ... ok
test tests::mixed ... ok
test tests::stable ... ok
test result: ok. 4 passed; 0 failed
```

### Вывод

Пройдены четыре теста. Проверены смешанный набор, одинаковые модули, пустой вектор и крайние значения i32.

