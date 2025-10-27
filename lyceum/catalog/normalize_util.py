__all__ = ['normalize_name']

import re


def normalize_name(name):

    name = name.lower().strip()
    name = re.sub(r'[^a-zа-я0-9ё]', '', name)

    possible_replaces = {
        'a': 'а',
        'ъ': 'ь',
        'b': 'в',
        'c': 'с',
        'e': 'е',
        'k': 'к',
        'm': 'м',
        'o': 'о',
        'p': 'р',
        'r': 'р',
        't': 'т',
        'x': 'х',
        'y': 'у',
        'ё': 'е',
        '3': 'з',
        '0': 'о',
        '1': 'l',
        'l': 'л',
        'u': 'и',
        'й': 'и',
    }

    for item in possible_replaces.items():
        name = name.replace(item[0], item[1])

    return name
