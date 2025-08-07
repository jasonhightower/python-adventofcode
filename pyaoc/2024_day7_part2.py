import sys
from utils import fio, text

def evaluate(expected:int, numbers:list[int], val:int = 0) -> bool:
    if len(numbers) == 0:
        return val == expected
    if evaluate(expected, numbers[1:], val*numbers[0]):
        return True
    if evaluate(expected, numbers[1:], val+numbers[0]):
        return True
    return evaluate(expected, numbers[1:], int(f"{val}{numbers[0]}"))

def run(expressions:list[str]):
    count = 0
    for expression in expressions:
        sections = expression.split(':')
        expected = int(sections[0])
        numbers = text.parse_numbers(sections[1])
        if evaluate(expected, numbers):
            count += expected
    return count

def main():
    args = sys.argv[1:]
    file_path = args[0]
    lines = fio.lines_from_file(file_path)
    print(run(lines))
 
if __name__ == '__main__':
    main()
