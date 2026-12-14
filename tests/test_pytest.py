"""Pytest test cases for RecipeRadar."""

import os
from file_handler import load_recipes, save_recipes
from recipe_matcher import clean_ingredients, find_matching_recipes
from recipe_manager import add_new_recipe


def test_clean_ingredients_removes_spaces_and_case():
    """Verify ingredient cleaning converts text to lowercase and trims spaces."""
    result = clean_ingredients(" Maggi , WATER, Maggi ")
    assert result == {"maggi", "water"}


def test_clean_ingredients_invalid_none():
    """Verify None input safely returns an empty set."""
    assert clean_ingredients(None) == set()


def test_full_match_detection():
    """Verify a recipe is returned as a full match when all ingredients exist."""
    recipes = {"Plain Maggi": {"maggi", "water"}}
    available = {"maggi", "water", "salt"}
    full_matches, partial_matches = find_matching_recipes(recipes, available)
    assert full_matches == ["Plain Maggi"]
    assert partial_matches == []


def test_partial_match_and_missing_ingredients():
    """Verify partial matches correctly report matched and missing sets."""
    recipes = {"Cheese Toast": {"bread", "cheese", "butter"}}
    available = {"bread", "butter"}
    full_matches, partial_matches = find_matching_recipes(recipes, available)
    assert full_matches == []
    assert len(partial_matches) == 1
    assert partial_matches[0][0] == "Cheese Toast"
    assert partial_matches[0][1] == {"bread", "butter"}
    assert partial_matches[0][2] == {"cheese"}


def test_empty_available_ingredients():
    """Verify empty ingredient set returns no matches."""
    recipes = {"Plain Maggi": {"maggi", "water"}}
    full_matches, partial_matches = find_matching_recipes(recipes, set())
    assert full_matches == []
    assert partial_matches == []


def test_add_recipe_invalid_colon_in_name():
    """Verify recipe names containing ':' are rejected."""
    recipes = {}
    success, message = add_new_recipe(recipes, "Bad:Name", "salt, oil")
    assert success is False
    assert ":" in message


def test_file_save_and_load_roundtrip():
    """Verify recipes saved to a text file can be loaded back identically."""
    temp_file = "tests/temp_pytest_recipes.txt"
    recipes = {"Peanut Chaat": {"peanuts", "onion", "lemon"}}
    try:
        assert save_recipes(recipes, temp_file) is True
        loaded = load_recipes(temp_file)
        assert loaded == recipes
    finally:
        if os.path.exists(temp_file):
            os.remove(temp_file)
