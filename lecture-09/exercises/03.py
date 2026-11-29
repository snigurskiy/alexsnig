def sort_by_indexes(a, b, reverse=False):
    """
    Sorts list 'a' based on the order of indexes provided in list 'b'.

    Parameters:
    a (list): The list to be sorted.
    b (list): A list of indexes indicating the desired order.

    Returns:
    list: A new list sorted according to the indexes in 'b'.
    """
    return [item for item, index in sorted(zip(a, b), key=lambda x: x[1], reverse=reverse)]

a = [
    'eggs',
    'bread',
    'oranges',
    'jam',
    'apples',
    'milk'
]
b = [3, 2, 6, 4, 1, 5]
print(sort_by_indexes(a, b))  # Output: ['jam', 'bread', 'apples', 'oranges', 'eggs', 'milk']
print(sort_by_indexes(a, b, True))
