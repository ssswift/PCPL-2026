# Лабораторная работа №4

МГТУ им. Н. Э. Баумана · Кафедра ИУ5

Парадигмы и конструкции языков программирования

**Функции и обработка данных в F#**

Стрижов Тимофей Владимирович · ИУ5-34Б · Москва, 2026

## Задание и способ решения

Сопоставить кортежи и каррирование, обычную и хвостовую рекурсию. Построить автомат по остатку количества единиц при делении на три. Исследовать вывод типов, обобщение и списковые выражения. Сравнить вложенные вызовы, поток и композицию. Для списка [4, 1, 3, 2] сумма квадратов чётных элементов равна 20 во всех трёх случаях.

## main.fsx

```fsharp
let pair (x,y) = x+y, x-y
let curried x y = x+y, x-y
printfn "1. %A %A" (pair (7,3)) (curried 7 3)

let rec sum lo hi = if lo > hi then 0 else lo + sum (lo+1) hi
let rec tail lo hi acc =
    if lo > hi then acc else tail (lo+1) hi (acc+lo)
printfn "2–3. %d %d" (sum 1 10) (tail 1 10 0)

// Состояние задаётся остатком числа единиц по модулю 3.
let rec zero = function
    | [] -> true
    | '1'::xs -> one xs
    | '0'::xs -> zero xs
    | _ -> false
and one = function
    | '1'::xs -> two xs
    | '0'::xs -> one xs
    | _ -> false
and two = function
    | '1'::xs -> zero xs
    | '0'::xs -> two xs
    | _ -> false
printfn "4. %A" (List.map (Seq.toList >> zero) ["1011"; "110"; "0"; "x"])

let apply (a:int,b:int,c:int,f) = f (a,b,c)
let applyC (a:int) (b:int) (c:int) f = f a b c
printfn "5. %d %d" (apply (1,2,3,fun (x,y,z) -> x+y+z))
                     (applyC 1 2 3 (fun x y z -> x+y+z))

let triple a b c = a,b,c
let specific a b c = a+0, b+0.0, c+""
printfn "6. %A %A" (triple true 1 'a') (specific 3 2.5 "F#")

let makeSum add = fun a b c -> add (add a b) c
let ints = makeSum (fun (x:int) y -> x+y)
let floats = makeSum (fun (x:float) y -> x+y)
let strings = makeSum (fun (x:string) y -> x+y)
printfn "7. %d %g %s" (ints 1 2 3) (floats 1.5 2.0 3.0) (strings "a" "b" "c")

let powers = [for n in 1..10 do if n%2=0 then yield n,n*n,n*n*n]
printfn "8. %A" powers
let rec squares (xs:int list) =
    if xs.IsEmpty then [] else xs.Head*xs.Head :: squares xs.Tail
let rec squaresM = function
    | [] -> []
    | _::_ as xs -> xs.Head*xs.Head :: squaresM xs.Tail
let data = [4;1;3;2]
printfn "9. %A %A" (squares data) (squaresM data)

let even n = n%2=0
let sq n = n*n
let plain xs = List.map sq (List.sort (List.filter even xs))
let a = List.sum (plain data)
let b = List.fold (+) 0 (plain data)
let c = List.zip data (List.map sq data)
printfn "10. %A" (a,b,c)

let pipe xs = xs |> List.filter even |> List.sort |> List.map sq
let d = data |> pipe |> List.sum
let e = data |> pipe |> List.fold (+) 0
let f = data |> List.map sq |> List.zip data
printfn "11. %A" (d,e,f)

let prep = List.filter even >> List.sort >> List.map sq
let aggregate = prep >> List.sum
let reduce = prep >> List.fold (+) 0
let join xs = (List.map sq >> List.zip xs) xs
let last = aggregate data, reduce data, join data
printfn "12. %A" last
if a<>b || (a,b,c)<>(d,e,f) || last<>(a,b,c) then failwith "Ошибка"
```

## Результаты выполнения

```console
$ dotnet fsi main.fsx
1. (10, 4) (10, 4)
2–3. 55 55
4. [true; false; true; false]
5. 6 6
6. (true, 1, 'a') (3, 2.5, "F#")
7. 6 6.5 abc
8. [(2, 4, 8); (4, 16, 64); (6, 36, 216); (8, 64, 512); (10, 100, 1000)]
9. [16; 1; 9; 4] [16; 1; 9; 4]
10. (20, 20, [(4, 16); (1, 1); (3, 9); (2, 4)])
11. (20, 20, [(4, 16); (1, 1); (3, 9); (2, 4)])
12. (20, 20, [(4, 16); (1, 1); (3, 9); (2, 4)])
```
