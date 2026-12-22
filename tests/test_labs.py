import io
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

labs = Path(__file__).resolve().parents[1] / "labs"
sys.path[:0] = [str(labs / name) for name in ("01", "02", "03")]

import functional
import procedural
from common import coefficients
from oop import Biquadratic
from experiment import factor_pairs
from lab_python_fp.field import field
from lab_python_fp.gen_random import gen_random
from lab_python_fp.unique import Unique
from lab_python_fp.process_data import f1, f2, f3, f4
from lab_python_fp.cm_timer import cm_timer_1, cm_timer_2


class LabTests(unittest.TestCase):
    def test_equations(self):
        cases = [
            ((1, -5, 4), [-2, -1, 1, 2]), ((1, -2, 1), [-1, 1]),
            ((1, 0, 1), []), ((1, 3, 2), []), ((1, 0, -16), [-2, 2]),
            ((1, -4, 0), [-2, 0, 2]), ((1, 0, 0), [0]),
            ((0, 1, -9), [-3, 3]), ((0, 0, 1), []), ((0, 0, 0), None)
        ]
        for abc, expected in cases:
            with self.subTest(abc=abc):
                self.assertEqual(functional.solve(*abc), expected)
                self.assertEqual(procedural.solve(*abc), expected)
                self.assertEqual(Biquadratic(*abc).solve(), expected)

    def test_input(self):
        with patch.object(sys, "argv", ["solver", "x", "-5"]), redirect_stdout(io.StringIO()):
            with patch("builtins.input", side_effect=["nan", "1", "4"]):
                self.assertEqual(coefficients(), (1, -5, 4))

    def test_rectangles(self):
        # 1×1, 1×2, 1×3, 1×4, 2×2
        self.assertEqual(factor_pairs((1, 5)), 5)

    def test_fields(self):
        rows = [{"a": 0, "b": None}, {}, {"a": None, "b": False}]
        self.assertEqual(list(field(rows, "a")), [0])
        self.assertEqual(list(field(rows, "a", "b")), [{"a": 0}, {"b": False}])

    def test_generators(self):
        self.assertEqual(list(gen_random(3, 5, 5)), [5, 5, 5])
        self.assertEqual(list(Unique(iter("аАаБ"), ignore_case=True)), ["а", "Б"])
        self.assertEqual(list(Unique("аАа")), ["а", "А"])

    def test_vacancies(self):
        rows = [{"job-name": name} for name in
                ("программист", "Программист", "Аналитик", "Программистка")]
        with redirect_stdout(io.StringIO()):
            jobs = f3(f2(f1(rows)))
            result = f4(jobs)
        self.assertEqual(jobs, ["программист с опытом Python"])
        self.assertTrue(100000 <= int(result[0].split()[-2]) <= 200000)

    def test_timer_propagates_error(self):
        for timer in (cm_timer_1, cm_timer_2):
            with redirect_stdout(io.StringIO()) as output:
                with self.assertRaises(ValueError), timer():
                    raise ValueError()
            self.assertIn("time:", output.getvalue())
