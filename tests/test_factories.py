"""Тесты для пакета recipecli.factories."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from recipecli.factories import create_heater, create_marinator, create_pipeline, create_slicer


class TestFactories(unittest.TestCase):
    def test_slicer_and_marinator(self) -> None:
        self.assertEqual(create_slicer(2.0)(["мясо"]), ["мясо_sliced_2.0mm"])
        self.assertEqual(create_marinator("соус")(["мясо"]), ["мясо_in_соус"])

    def test_pipeline_empty_and_full(self) -> None:
        pipe = create_pipeline([create_slicer(2.0), create_heater(80)])
        self.assertEqual(pipe(["лук"]), ["лук_sliced_2.0mm_heated_80°C"])
        self.assertEqual(pipe([]), [])
