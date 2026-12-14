# RecipeRadar: What Can I Cook Today?

## 1. Project Description
**RecipeRadar** is a menu-driven Python console application built for hostel students who have a limited set of ingredients and want to know what they can cook right away. The application stores recipes and their required ingredients in a dictionary backed by a text file (`data/recipes.txt`), compares the student's available ingredients using Python set operations, suggests recipes they can make **fully** or **partly**, lists exact **missing ingredients**, and allows users to add and save new recipes permanently.

## 2. Project Objectives
- Help students quickly decide what to cook using available ingredients.
- Demonstrate core Python programming fundamentals (Units I–V) using clean, beginner-friendly modular code.
- Apply Python set operations (`issubset`, `intersection`, `difference`) to solve a real-world matching problem.
- Persist recipe data using text file handling and handle missing files or invalid inputs safely with exception handling.
- Follow software engineering practices including unit testing (`unittest` and `pytest`), Pylint code quality checks, and Git/GitHub version control.

## 3. Features and Functionalities
1. **Find Recipes by Ingredients**: Enter available ingredients (comma-separated) to see:
   - **Full Matches**: Recipes that can be cooked immediately with 100% of required ingredients available.
   - **Partial Matches**: Recipes that match at least one ingredient, displaying both what you already have and what is missing.
2. **Add New Recipes**: Validate and add custom recipes with their ingredients and save them permanently to `data/recipes.txt`.
3. **View All Saved Recipes**: Display every recipe currently stored in the system.
4. **Automatic File Initialization & Error Handling**: Automatically creates `data/recipes.txt` with 10 default hostel recipes if the file is missing.

## 4. Python Concepts Used (Units I–V)
- **Unit I (Fundamentals)**: Variables, data types, operators, type casting (`str()`), `input()` / `print()`.
- **Unit II (Control Structures)**: `if-elif-else` conditions, `while True` menu loop, `for` loops, `break`, logical operators (`and`, `in`).
- **Unit III (Functions & Modular Programming)**: User-defined functions with parameters and return values, separated cleanly across multiple Python modules (`main.py`, `file_handler.py`, `recipe_matcher.py`, `recipe_manager.py`).
- **Unit IV (Data Structures, Strings, Files & Exceptions)**: Dictionaries (`recipes`), Sets (`issubset`, `intersection`, `difference`), Lists, Tuples, String operations (`.strip()`, `.lower()`, `.split()`, `.join()`), Text File Handling (`open()`, read/write), and Exception Handling (`try...except FileNotFoundError`, `OSError`).
- **Unit V (Testing, Code Quality & Git)**: `unittest`, `pytest`, `pylint`, Git branches, commits, and Pull Requests on GitHub.

## 5. Project Folder Structure
```text
RecipeRadar/
├── main.py                  # Menu-driven entry point
├── file_handler.py          # Load and save recipes in data/recipes.txt
├── recipe_matcher.py        # Clean input and match recipes using sets
├── recipe_manager.py        # Validate, add, and display recipes
├── data/
│   └── recipes.txt          # Stored recipes (Recipe Name:ing1,ing2,...)
├── tests/
│   ├── __init__.py
│   ├── test_unittest.py     # Test cases using unittest
│   └── test_pytest.py       # Test cases using pytest
└── README.md                # Project documentation
```

## 6. Instructions to Execute the Project

### Run the Application
Open a terminal inside the `RecipeRadar` folder and run:
```bash
python main.py
```

### Run Unit Tests (`unittest`)
```bash
python -m unittest discover -s tests -p "test_unittest.py" -v
```

### Run Pytest (`pytest`)
```bash
python -m pytest tests/test_pytest.py -v
```

### Run Pylint Code Quality Check
```bash
pylint main.py file_handler.py recipe_matcher.py recipe_manager.py
```

## 7. Team Members and Responsibilities
| Sl. No. | Team Member | Assigned Module / Responsibility |
| :--- | :--- | :--- |
| 1 | **Satyam** | Project architecture, `main.py` menu integration, GitHub repository & PR management |
| 2 | **Jm Alvina Esther** | `file_handler.py` & `data/recipes.txt` (file handling & exception handling) |
| 3 | **Alaina Tabassum** | `recipe_matcher.py` (set operations & string input cleaning) |
| 4 | **Mohammed Zayan Kaleem** | `recipe_manager.py` (adding, validating & displaying recipes) |
| 5 | **Shubhankar Nayak** | `tests/` (`unittest` & `pytest` test cases) & `README.md` documentation |

## 8. GitHub Repository Link
[https://github.com/satyam-200503/RecipeRadar](https://github.com/satyam-200503/RecipeRadar)
