"""One-line recipe for the perfect grilled cheese sandwich.

Prints the recipe and writes it to entry.txt in the output directory,
falling back through a few locations so it always lands somewhere.
"""

import os

LINE = "Spread 1 tsp mayo per outside, edge-to-edge, on 2 1/2-inch sourdough slices, dust with Parmesan, fill with 3 oz grated Gruyère–sharp cheddar (2:1), lid-cook on medium-low 4 min, flip 3, rest 1."


def main():
    print(LINE)
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.extend(["/output/entry.txt", "output/entry.txt", "./entry.txt"])
    for target in targets:
        try:
            parent = os.path.dirname(target)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(target, "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            break
        except Exception:
            continue


if __name__ == "__main__":
    main()
