#!/usr/bin/env python3
"""One Pan, One Perfect Omelette - make.fun bounty entry.

Writes one complete omelette recipe as plain text to /output/entry.txt.
Gate: UTF-8 text, 1 to 1000 characters, not only whitespace.
Stdlib only. No network, no files read, no secrets.
"""

import os

ENTRY = """One Pan, One Perfect Omelette (serves 1, 8 minutes)

Ingredients: 3 large eggs; 1 tbsp cold water; salt, pepper; 1 tbsp butter; 40 g grated Gruyere; 5 sliced mushrooms; 1 tbsp chives.

Method
1. Whisk eggs, water, salt and pepper 20 seconds until pale and streak-free.
2. Melt butter over medium heat until foaming, about 1 minute; swirl to coat.
3. Cook mushrooms 2 minutes until golden.
4. Pour in eggs, wait 20 seconds, stir gently 30 seconds, pulling set edges to the centre.
5. While the top is wet, scatter cheese and chives, fold in thirds, slide onto a warm plate.

Variations
- Smoky Spanish: 30 g diced chorizo and smoked paprika instead of mushrooms; finish with parsley.
- Green garden: 30 g feta instead of Gruyere, spinach with the mushrooms; finish with lemon zest.

Tips
- Cold water whisked in: steam lifts the eggs as they set.
- Take it off while the top shines wet; residual heat finishes the centre.
- Medium heat only: butter foams, never browns, or the eggs turn rubbery.
"""


def main() -> None:
    text = ENTRY.strip() + "\n"
    if not (1 <= len(text) <= 1000):
        raise SystemExit(f"entry length {len(text)} outside 1-1000")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
