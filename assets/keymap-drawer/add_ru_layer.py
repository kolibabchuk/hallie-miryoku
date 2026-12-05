#!/usr/bin/env python3
"""Insert an Extra (RU) layer into keymap-drawer's parsed YAML.

Maps QWERTY key taps on the Extra layer to macOS Russian - PC characters
while preserving all hold modifiers, layer activators, and thumb keys.
"""

import copy
import sys
import yaml

QWERTY_TO_RU = {
    "Q": "Й", "W": "Ц", "E": "У", "R": "К", "T": "Е",
    "Y": "Н", "U": "Г", "I": "Ш", "O": "Щ", "P": "З",
    "[": "Х", "]": "Ъ",
    "A": "Ф", "S": "Ы", "D": "В", "F": "А", "G": "П",
    "H": "Р", "J": "О", "K": "Л", "L": "Д", ";": "Ж", "'": "Э",
    "Z": "Я", "X": "Ч", "C": "С", "V": "М", "B": "И",
    "N": "Т", "M": "Ь", ",": "Б", ".": "Ю", "/": ".",
}


def translate(item):
    if isinstance(item, list):
        return [translate(x) for x in item]
    if isinstance(item, str):
        return QWERTY_TO_RU.get(item, item)
    if isinstance(item, dict):
        out = copy.deepcopy(item)
        if isinstance(out.get("t"), str):
            out["t"] = QWERTY_TO_RU.get(out["t"], out["t"])
        return out
    return item


def main():
    path = sys.argv[1]
    with open(path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)

    layers = data.get("layers", {})
    if "Extra" not in layers:
        return

    new_layers = {}
    for name, keys in layers.items():
        new_layers[name] = keys
        if name == "Extra":
            new_layers["Extra (RU)"] = translate(keys)

    data["layers"] = new_layers
    with open(path, "w", encoding="utf-8") as f:
        yaml.safe_dump(data, f, allow_unicode=True, sort_keys=False)


if __name__ == "__main__":
    main()
