"""Тесты для пакета recipecli.decorators."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from recipecli.decorators import count_calls, retry


class TestDecorators(unittest.TestCase):
    def test_count_calls(self) -> None:
        @count_calls
        def sample(x: int) -> int:
            return x + 1

        sample(1)
        sample(2)
        self.assertEqual(sample.call_count, 2)

    def test_retry_recovers(self) -> None:
        attempts = {"n": 0}

        @retry(times=3)
        def flaky() -> str:
            attempts["n"] += 1
            if attempts["n"] < 2:
                raise ValueError("fail")
            return "ok"

        self.assertEqual(flaky(), "ok")
