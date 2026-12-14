"""File handling module for loading and saving recipes in a text file."""

DEFAULT_FILENAME = "data/recipes.txt"

DEFAULT_RECIPES = {
    "Plain Maggi": {"maggi", "water"},
    "Masala Maggi": {"maggi", "water", "onion", "tomato", "oil"},
    "Bread Omelette": {"bread", "eggs", "onion", "salt", "oil"},
    "Masala Omelette": {"eggs", "onion", "chilli", "salt", "oil"},
    "Cheese Toast": {"bread", "cheese", "butter"},
    "Jeera Rice": {"rice", "cumin", "ghee", "salt", "water"},
    "Curd Rice": {"rice", "curd", "salt", "oil"},
    "Poha": {"poha", "onion", "peanuts", "salt", "oil", "lemon"},
    "Aloo Paratha": {"flour", "potato", "onion", "salt", "oil"},
    "Banana Milkshake": {"banana", "milk", "sugar"}
}


def save_recipes(recipes, filename=DEFAULT_FILENAME):
    """Save the recipes dictionary into a text file."""
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for name in recipes:
                ingredients_set = recipes[name]
                sorted_items = sorted(ingredients_set)
                ingredients_str = ",".join(sorted_items)
                file.write(name + ":" + ingredients_str + "\n")
        return True
    except OSError:
        print("Error: Could not save recipes to " + filename)
        return False


def load_recipes(filename=DEFAULT_FILENAME):
    """Load recipes from a text file into a dictionary."""
    recipes = {}
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if line != "" and ":" in line:
                    parts = line.split(":")
                    name = parts[0].strip()
                    ing_list = parts[1].split(",")

                    ing_set = set()
                    for item in ing_list:
                        clean_item = item.strip().lower()
                        if clean_item != "":
                            ing_set.add(clean_item)

                    if name != "" and len(ing_set) > 0:
                        recipes[name] = ing_set
        return recipes
    except FileNotFoundError:
        # Copy default recipes into a fresh dictionary
        for name in DEFAULT_RECIPES:
            recipes[name] = set(DEFAULT_RECIPES[name])
        save_recipes(recipes, filename)
        return recipes
