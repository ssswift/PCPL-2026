import json
import re
import sys
from pathlib import Path

if __package__:
    from .field import field
    from .gen_random import gen_random
    from .unique import Unique
    from .cm_timer import cm_timer_1
    from .print_result import print_result
else:
    from field import field
    from gen_random import gen_random
    from unique import Unique
    from cm_timer import cm_timer_1
    from print_result import print_result


@print_result
def f1(arg):
    return sorted(Unique(field(arg, "job-name"), ignore_case=True), key=str.casefold)


@print_result
def f2(arg):
    return list(filter(re.compile(r"программист\b", re.I).match, arg))


@print_result
def f3(arg):
    return list(map(lambda x: x + " с опытом Python", arg))


@print_result
def f4(arg):
    salaries = gen_random(len(arg), 100000, 200000)
    return [f"{job}, зарплата {pay} руб." for job, pay in zip(arg, salaries)]


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("data_light.json")
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    with cm_timer_1():
        f4(f3(f2(f1(data))))
