"""Recipe management module for adding, validating, and displaying recipes."""

from file_handler import save_recipes, DEFAULT_FILENAME
from recipe_matcher import clean_ingredients


def add_new_recipe(recipes, name, raw_ingredients, filename=DEFAULT_FILENAME):
    """Validate and add a new recipe to the dictionary and save to file.

    Returns a tuple: (success_boolean, status_message)
    """
    clean_name = name.strip()
    if clean_name == "":
        return (False, "Recipe name cannot be empty.")

    if ":" in clean_name:
        return (False, "Recipe name cannot contain the ':' character.")

    ing_set = clean_ingredients(raw_ingredients)
    if len(ing_set) == 0:
        return (False, "Please enter at least one valid ingredient.")

    recipes[clean_name] = ing_set
    saved = save_recipes(recipes, filename)

    if saved:
        return (True, "Recipe '" + clean_name + "' added and saved!")
    return (False, "Recipe added in memory, but could not save to file.")


def display_all_recipes(recipes):
    """Print all stored recipes and their ingredients."""
    print("\n--- All Saved Recipes ---")
    if len(recipes) == 0:
        print("No recipes stored yet.")
        return

    count = 1
    for name in recipes:
        sorted_ings = sorted(recipes[name])
        ing_text = ", ".join(sorted_ings)
        print(str(count) + ". " + name + " : " + ing_text)
        count = count + 1
