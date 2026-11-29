def sum_by(lst, fn):
    """
    Sums the elements of lst after applying fn to each element.

    Args:
        lst: A list of numbers.
        fn: A function that takes a single argument and returns a number.

    Returns:
        The sum of fn(x) for each x in lst.
    """
    return sum(map(fn, lst))
data = [
    { 'n': 4 },
    { 'n': 2 },
    { 'n': 8 },
    { 'n': 6 } 
]
print(sum_by(data, lambda x: x['n']))  # Output: 20