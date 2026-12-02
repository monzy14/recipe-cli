"""Тесты для пакета recipecli.pipeline."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from recipecli.factories import create_heater, create_slicer
from recipecli.pipeline import CookingPipeline


class TestCookingPipeline(unittest.TestCase):
    def test_process_and_iter(self) -> None:
        pipe = CookingPipeline([create_slicer(2.0), create_heater(100)])
        self.assertEqual(len(pipe), 2)
        self.assertEqual(len(list(pipe)), 2)
        self.assertEqual(pipe.process(["картофель"]), ["картофель_sliced_2.0mm_heated_100°C"])
