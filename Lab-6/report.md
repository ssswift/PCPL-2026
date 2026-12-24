# Лабораторная работа №6

МГТУ им. Н. Э. Баумана · Кафедра ИУ5

Парадигмы и конструкции языков программирования

**Сортировка по модулю на Rust**

Стрижов Тимофей Владимирович · ИУ5-34Б · Москва, 2026

## Задание и способ решения

Перенести задачу 4 из ЛР3 на Rust. Макрос создаёт вектор i32. Reverse меняет порядок ключей, а устойчивая сортировка сохраняет порядок равных модулей. Метод unsigned_abs позволяет представить модуль минимального i32. Проверить смешанные данные, совпадения, пустой ввод и границы диапазона.

## main.rs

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

## Rust Playground · вывод Run и Test

```console
[123, 100, -100, -30, 30, 4, -4, 1, -1, 0]

running 4 tests
test tests::boundary ... ok
test tests::empty ... ok
test tests::mixed ... ok
test tests::stable ... ok
test result: ok. 4 passed; 0 failed
```
