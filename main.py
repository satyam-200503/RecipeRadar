"""Main menu-driven console program for RecipeRadar: What Can I Cook Today?"""

from file_handler import load_recipes
from recipe_matcher import clean_ingredients, find_matching_recipes
from recipe_manager import add_new_recipe, display_all_recipes


def show_menu():
    """Print the main menu options."""
    print("\n====================================")
    print("  RECIPERADAR: What Can I Cook?")
    print("====================================")
    print("1. Find recipes from my ingredients")
    print("2. Add a new recipe")
    print("3. View all recipes")
    print("4. Exit")
    print("====================================")


def handle_search(recipes):
    """Ask the user for available ingredients and print recipe suggestions."""
    print("\n--- Find What You Can Cook ---")
    user_input = input("Enter ingredients you have (separated by commas): ")
    available = clean_ingredients(user_input)

    if len(available) == 0:
        print("You did not enter any ingredients!")
        return

    result = find_matching_recipes(recipes, available)
    full_matches = result[0]
    partial_matches = result[1]

    print("\n=== 1. Recipes You Can Make FULLY ===")
    if len(full_matches) == 0:
        print("No full matches found.")
    else:
        count = 1
        for name in full_matches:
            print(str(count) + ". " + name + " (All ingredients available!)")
            count = count + 1

    print("\n=== 2. Recipes You Can Make PARTLY ===")
    if len(partial_matches) == 0:
        print("No partial matches found.")
    else:
        count = 1
        for entry in partial_matches:
            name = entry[0]
            have = sorted(entry[1])
            missing = sorted(entry[2])
            print(str(count) + ". " + name)
            print("   You have : " + ", ".join(have))
            print("   Missing  : " + ", ".join(missing))
            count = count + 1


def handle_add_recipe(recipes):
    """Prompt the user to add a new recipe."""
    print("\n--- Add a New Recipe ---")
    name = input("Enter recipe name: ")
    raw_ingredients = input("Enter ingredients (separated by commas): ")

    result = add_new_recipe(recipes, name, raw_ingredients)
    print(result[1])


def main():
    """Run the main application loop."""
    recipes = load_recipes()

    while True:
        show_menu()
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            handle_search(recipes)
        elif choice == "2":
            handle_add_recipe(recipes)
        elif choice == "3":
            display_all_recipes(recipes)
        elif choice == "4":
            print("Thank you for using RecipeRadar. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
