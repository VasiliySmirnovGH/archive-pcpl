import argparse
import json
import re
from pathlib import Path

if __package__:
    from .cm_timer import cm_timer_1
    from .field import field
    from .gen_random import gen_random
    from .print_result import print_result
    from .unique import Unique
else:
    from cm_timer import cm_timer_1
    from field import field
    from gen_random import gen_random
    from print_result import print_result
    from unique import Unique


@print_result
def f1(arg):
    return sorted(Unique(field(arg, "job-name"), ignore_case=True), key=str.casefold)


@print_result
def f2(arg):
    return list(filter(re.compile(r"^программист\b", re.I).match, arg))


@print_result
def f3(arg):
    return list(map(lambda x: x + " с опытом Python", arg))


@print_result
def f4(arg):
    salaries = gen_random(len(arg), 100_000, 200_000)
    return [f"{job}, зарплата {pay} руб." for job, pay in zip(arg, salaries)]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    default = Path(__file__).resolve().parents[1] / "sample.json"
    parser.add_argument("path", nargs="?", type=Path, default=default)
    data = json.loads(parser.parse_args().path.read_text(encoding="utf-8-sig"))
    with cm_timer_1():
        f4(f3(f2(f1(data))))
