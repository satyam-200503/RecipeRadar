"""Recipe matching module using Python sets, lists, tuples, and string operations."""


def clean_ingredients(raw_text):
    """Convert comma-separated text into a clean set of lowercase ingredients."""
    available = set()
    if raw_text is None:
        return available

    raw_items = raw_text.split(",")
    for item in raw_items:
        clean_item = item.strip().lower()
        if clean_item != "":
            available.add(clean_item)

    return available


def find_matching_recipes(recipes, available):
    """Find full and partial recipe matches using set operations.

    Returns a tuple: (full_matches, partial_matches)
    - full_matches: list of recipe names the user can cook fully
    - partial_matches: list of tuples (recipe_name, have_set, missing_set)
    """
    full_matches = []
    partial_matches = []

    if len(available) == 0:
        return (full_matches, partial_matches)

    for name in recipes:
        required = recipes[name]

        # Set operations: issubset, intersection, difference
        if required.issubset(available):
            full_matches.append(name)
        else:
            have = required.intersection(available)
            if len(have) > 0:
                missing = required.difference(available)
                partial_matches.append((name, have, missing))

    return (full_matches, partial_matches)
