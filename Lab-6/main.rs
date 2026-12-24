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
