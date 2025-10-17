import re


def normalize_name(name):

    name = name.lower().strip()
    name = re.sub(r"[^a-zа-я0-9ё]", "", name)

    possible_replaces = {
        "а": "a",
        "с": "c",
        "е": "e",
        "о": "o",
        "р": "p",
        "х": "x",
        "у": "y",
        "к": "k",
    }

    for item in possible_replaces.items():
        name = name.replace(item[1], item[0])

    return name
