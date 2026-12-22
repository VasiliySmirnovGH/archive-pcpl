// 1. Два варианта вычисления площади согласованы с периметром.
let rectangle (a, b) = a * b, 2 * (a + b)
let rectangleCurried a b = rectangle (a, b)

// 2–3. Сумма квадратов от 1 до n.
let rec sumSquares n =
    if n <= 0 then 0 else n*n + sumSquares (n-1)

let sumTail n =
    let rec loop acc k =
        if k <= 0 then acc else loop (acc + k*k) (k-1)
    loop 0 n

// 4. Состояние светофора после n переходов.
let rec red n = if n <= 0 then "Красный" else green (n-1)
and green n = if n <= 0 then "Зелёный" else yellow (n-1)
and yellow n = if n <= 0 then "Жёлтый" else red (n-1)

// 5. Передача операции как параметра.
let applyTuple (a:int, b:int, c:int, f) = f (a,b,c)
let applyCurried (a:int) (b:int) (c:int) f = f a b c

// 6. Обобщение и вывод типов из операций в теле функции.
let triple a b c = a,b,c
let typed a b c = a + 0, b + 0.0, c + ""

// 7. Сначала задаём схему свёртки, затем фиксируем операцию.
let combine op a b c = op (op a b) c
let addInts = combine (fun (a:int) b -> a + b)
let addFloats = combine (fun (a:float) b -> a + b)
let addStrings = combine (fun (a:string) b -> a + b)

// 8–9. Списковые выражения и два способа разбора списка.
let numbers = [1..10]
let powers = [for x in numbers do if x%2 = 0 then yield x,x*x,x*x*x]

let rec squaresIf (xs:int list) =
    if xs.IsEmpty then []
    else xs.Head * xs.Head :: squaresIf xs.Tail

let rec squaresMatch = function
    | [] -> []
    | _::_ as xs -> xs.Head * xs.Head :: squaresMatch xs.Tail

let square x = x*x
let even x = x%2 = 0

// 10. Вложенные вызовы.
let ordinary xs =
    let ys = List.sort (List.map square (List.filter even xs))
    List.sum ys, List.fold (+) 0 ys, List.zip ys (List.map square ys)

// 11. Поток.
let pipeline xs =
    let ys = xs |> List.filter even |> List.map square |> List.sort
    let pairs = ys |> List.map square |> List.zip ys
    (ys |> List.sum), (ys |> List.fold (+) 0), pairs

// 12. Композиция.
let prepare = List.filter even >> List.map square >> List.sort
let aggregate = prepare >> List.sum
let reduce = prepare >> List.fold (+) 0
let pair = prepare >> (fun ys -> (List.map square >> List.zip ys) ys)
let composed xs = aggregate xs, reduce xs, pair xs

[<EntryPoint>]
let main _ =
    printfn "1. %A / %A" (rectangle (4,5)) (rectangleCurried 4 5)
    printfn "2–3. %d / %d" (sumSquares 10) (sumTail 10)
    printfn "4. %A" (List.map red [0..3])
    printfn "5. %d / %d" (applyTuple (1,2,3,fun (x,y,z) -> x+y+z))
        (applyCurried 1 2 3 (fun x y z -> x+y+z))
    printfn "6. %A / %A" (triple true "F#" 3) (typed 1 2.5 "abc")
    printfn "7. %d / %.1f / %s" (addInts 1 2 3) (addFloats 1.0 2.5 3.0)
        (addStrings "а" "б" "в")
    printfn "8. %A" powers
    printfn "9. %A / %A" (squaresIf numbers) (squaresMatch numbers)
    for i, methodFn in List.indexed [ordinary; pipeline; composed] do
        let result = methodFn (List.rev numbers)
        printfn "%d. %A" (10+i) result
        if result <> ordinary numbers then failwith "Разные результаты"
    if squaresIf numbers <> squaresMatch numbers || sumSquares 10 <> sumTail 10 then
        failwith "Ошибка рекурсии"
    0
