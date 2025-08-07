import sys
from functools import reduce
from utils import fio, text

def histogram(numbers) -> dict:
    counts = {}
    for num in numbers:
        if num in counts:
            counts[num] += 1
        else:
            counts[num] = 1
    return counts

def safe_get(items, key, _default):
    if key in items:
        return items[key]
    return _default

def run(lines:list[str]) -> int:
    lists = list(zip(*[text.parse_numbers(line) for line in lines]))

    lists = [list(item) for item in lists]

    left = lists[0]
    right = histogram(lists[1])

    left = map(lambda n: n * safe_get(right, n, 0), left)
    return sum(left)

def main():
    args = sys.argv[1:]
    file_path = args[0]
    lines = fio.lines_from_file(file_path)
    print(run(lines))
 
if __name__ == '__main__':
    main()
