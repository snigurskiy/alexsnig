def sort_dict_by_key(d, reverse=False):
    """
    Sorts a dictionary by its keys.

    Parameters:
    d (dict): The dictionary to be sorted.
    reverse (bool): If True, sorts in descending order. Default is False.

    Returns:
    dict: A new dictionary sorted by keys.
    """
    items = d.items()                  # отримуємо пари ключ-значення
    sorted_items = sorted(
        items,
        reverse=reverse
    )                                  # сортуємо пари за ключем
    result = dict(sorted_items)        # перетворюємо назад у словник
    return result


d = {
    'one': 1,
    'three': 3,
    'five': 5,
    'two': 2,
    'four': 4
}

print(sort_dict_by_key(d))
print(sort_dict_by_key(d, True))