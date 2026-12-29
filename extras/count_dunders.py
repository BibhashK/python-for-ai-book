"""Which dunder methods do your installed packages define?

Run it with:            python extras/count_dunders.py
Or name the packages:   python extras/count_dunders.py pandas groq

It reads the Python files only. Parts written in C are not counted.
"""
import ast
import sys
from collections import Counter
from importlib.util import find_spec
from pathlib import Path

names = sys.argv[1:] or ["numpy", "pandas", "sklearn", "pydantic",
                         "google.genai", "groq"]
found_in = Counter()
checked = 0

for name in names:
    try:
        spec = find_spec(name)
    except ModuleNotFoundError:
        spec = None
    if spec is None or not spec.submodule_search_locations:
        print("Not installed:", name)
        continue
    checked += 1
    methods = set()
    for folder in spec.submodule_search_locations:
        for file in Path(folder).rglob("*.py"):
            if "tests" in file.parts:
                continue
            try:
                tree = ast.parse(file.read_bytes())
            except SyntaxError:
                continue
            for node in ast.walk(tree):
                if isinstance(node, ast.ClassDef):
                    methods |= {item.name for item in node.body
                                if isinstance(item, ast.FunctionDef)
                                and item.name.startswith("__")
                                and item.name.endswith("__")}
    found_in.update(methods)

print(f"Defined in how many of {checked} packages:")
for method, count in found_in.most_common(20):
    print(f"{method:15} {count}")
