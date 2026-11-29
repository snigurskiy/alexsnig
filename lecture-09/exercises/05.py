def average_by(lst, fn=lambda x: x):
    return sum(map(fn, lst)) / len(lst)

data = [
    {'n': 4},
    {'n': 2},
    {'n': 8},
    {'n': 6}
]

print(average_by(data, lambda x: x['n']))
# 5.0