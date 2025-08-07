import sys
from utils import fio, text


def run(lines:list[str]) -> int:
    num_lines = [text.parse_numbers(line) for line in lines]
    lists = zip(*num_lines)
    print(lists)
    return 0

def main():
    args = sys.argv
    file_path = args[0]
    lines = fio.lines_from_file(file_path)
    run(lines)
 
if __name__ == '__main__':
    main()
