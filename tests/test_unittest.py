"""Unit tests for RecipeRadar using Python's built-in unittest module."""

import os
import unittest
from file_handler import load_recipes, save_recipes
from recipe_matcher import clean_ingredients, find_matching_recipes
from recipe_manager import add_new_recipe


class TestRecipeRadar(unittest.TestCase):
    """Test cases for valid and invalid inputs across RecipeRadar modules."""

    def setUp(self):
        """Prepare sample recipes and a temporary test file before each test."""
        self.sample_recipes = {
            "Plain Maggi": {"maggi", "water"},
            "Cheese Toast": {"bread", "cheese", "butter"},
            "Banana Milkshake": {"banana", "milk", "sugar"}
        }
        self.test_file = "tests/temp_recipes.txt"

    def tearDown(self):
        """Remove temporary test file after each test if it exists."""
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_clean_ingredients_valid(self):
        """Test valid comma-separated ingredient cleaning."""
        result = clean_ingredients("  Eggs, ONION , salt ")
        self.assertEqual(result, {"eggs", "onion", "salt"})

    def test_clean_ingredients_empty(self):
        """Test invalid/empty ingredient string returns empty set."""
        result = clean_ingredients("   ,  , ")
        self.assertEqual(result, set())

    def test_find_full_and_partial_matches(self):
        """Test full match, partial match, and missing ingredients."""
        available = {"maggi", "water", "bread"}
        full_matches, partial_matches = find_matching_recipes(
            self.sample_recipes, available
        )
        self.assertEqual(full_matches, ["Plain Maggi"])
        self.assertEqual(len(partial_matches), 1)
        self.assertEqual(partial_matches[0][0], "Cheese Toast")
        self.assertEqual(partial_matches[0][1], {"bread"})
        self.assertEqual(partial_matches[0][2], {"cheese", "butter"})

    def test_find_matches_no_overlap(self):
        """Test ingredients that do not match any recipe."""
        available = {"chocolate", "ice"}
        full_matches, partial_matches = find_matching_recipes(
            self.sample_recipes, available
        )
        self.assertEqual(full_matches, [])
        self.assertEqual(partial_matches, [])

    def test_add_recipe_valid(self):
        """Test adding a valid new recipe and saving it to file."""
        success, message = add_new_recipe(
            self.sample_recipes,
            "Cold Coffee",
            "milk, coffee, sugar",
            self.test_file
        )
        self.assertTrue(success)
        self.assertIn("Cold Coffee", self.sample_recipes)
        self.assertIn("added", message)

    def test_add_recipe_invalid_empty_name(self):
        """Test rejecting a recipe with an empty name."""
        success, message = add_new_recipe(
            self.sample_recipes, "   ", "milk, sugar", self.test_file
        )
        self.assertFalse(success)
        self.assertIn("empty", message)

    def test_add_recipe_invalid_empty_ingredients(self):
        """Test rejecting a recipe with no ingredients."""
        success, message = add_new_recipe(
            self.sample_recipes, "Empty Dish", " , ", self.test_file
        )
        self.assertFalse(success)
        self.assertIn("ingredient", message)

    def test_save_and_load_recipes(self):
        """Test saving recipes to a file and loading them back."""
        saved = save_recipes(self.sample_recipes, self.test_file)
        self.assertTrue(saved)
        loaded = load_recipes(self.test_file)
        self.assertEqual(loaded, self.sample_recipes)


if __name__ == "__main__":
    unittest.main()
