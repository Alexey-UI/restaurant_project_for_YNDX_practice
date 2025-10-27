__all__ = ['normalize_name']

import re


def normalize_name(name):

    name = name.lower().strip()
    name = re.sub(r'[^a-zа-я0-9ё]', '', name)

    possible_replaces = {
        'a': 'а',
        'c': 'с',
        'e': 'е',
        'o': 'о',
        'p': 'р',
        'x': 'х',
        'y': 'у',
        'k': 'к',
        'm': 'м',
        't': 'т',
        'b': 'в',
        'r': 'р',
        'h': 'н',
        'u': 'и',
        'i': 'и',
        'j': 'й',
        'g': 'д',
        'ъ': 'ь',
        'й': 'и',
        '0': 'о',
        '3': 'з',
        'ё': 'е',
        '1': 'l',
        'l': 'л',
    }

    for item in possible_replaces.items():
        name = name.replace(item[0], item[1])

    return name
