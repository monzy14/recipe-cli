"""Тесты для пакета recipecli.analyzers."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from recipecli.analyzers import Recipe
from recipecli.factories import create_slicer


class TestRecipe(unittest.TestCase):
    def test_recipe_call_and_history(self) -> None:
        recipe = Recipe(["мясо", "лук"])
        recipe(create_slicer(3.0))
        self.assertEqual(len(recipe), 2)
        self.assertEqual(recipe.history(), ["Резка 3.0мм"])
        self.assertIn("мясо_sliced_3.0mm", str(recipe))
