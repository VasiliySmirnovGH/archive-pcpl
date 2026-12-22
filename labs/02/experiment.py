"""Модель получения партий и расчёт количества пар делителей."""
import asyncio
from concurrent.futures import ProcessPoolExecutor
from math import isqrt
from time import perf_counter

BATCHES = [(n, n + 10000) for n in range(1, 40001, 10000)]


async def receive(batch):
    # Имитируем ожидание ответа без обращения к сети.
    await asyncio.sleep(0.1)
    return batch


def factor_pairs(batch):
    # Для каждой площади n считаем прямоугольники a × b, где a <= b.
    start, stop = batch
    return sum(n % a == 0 for n in range(start, stop)
               for a in range(1, isqrt(n) + 1))


async def main():
    start = perf_counter()
    sequential = [await receive(b) for b in BATCHES]
    t1 = perf_counter()
    concurrent = await asyncio.gather(*map(receive, BATCHES))
    t2 = perf_counter()
    expected = list(map(factor_pairs, sequential))
    t3 = perf_counter()
    with ProcessPoolExecutor(max_workers=2) as pool:
        actual = list(pool.map(factor_pairs, concurrent))
    end = perf_counter()

    if sequential != concurrent or expected != actual:
        raise RuntimeError("Результаты разошлись")
    print(f"Ожидание подряд    {t1-start:.4f} с")
    print(f"Ожидание asyncio   {t2-t1:.4f} с")
    print(f"Один процесс       {t3-t2:.4f} с")
    print(f"Два процесса       {end-t3:.4f} с")
    print("По партиям:", actual)
    print("Всего прямоугольников:", sum(actual))


if __name__ == "__main__":
    asyncio.run(main())
