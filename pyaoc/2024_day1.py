import sys
from functools import reduce
from utils import fio, text

def run(lines:list[str]) -> int:
    lists = list(zip(*[text.parse_numbers(line) for line in lines]))
    lists = [list(item) for item in lists]
    lists[0].sort()
    lists[1].sort()

    comb = [abs(item[0] - item[1]) for item in list(zip(lists[0], lists[1]))]
    return sum(comb)

def main():
    args = sys.argv[1:]
    file_path = args[0]
    lines = fio.lines_from_file(file_path)
    print(run(lines))
 
if __name__ == '__main__':
    main()
