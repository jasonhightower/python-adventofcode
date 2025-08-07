import sys
from utils import fio, text

def expect_text(text:str, i, expected:str) -> bool:
    return text[i:].startswith(expected)

def expect_digit(text:str, i, maxlen):
    for j in range(i, i+3):
        if not text[j].isnumeric():
            if i == j:
                return None, i
            return int(text[i:j]), j
    return int(text[i:i+3]), i+3

def parse_mul(text:str, i):
    if not expect_text(text, i+1, 'ul('):
        return None, i+1
    i += 4
    x, i = expect_digit(text, i, 3)
    if x is None:
        return None, i
    if not expect_text(text, i, ','):
        return None, i
    i += 1
    y, i = expect_digit(text, i, 3)
    if y is None:
        return None, i
    if not expect_text(text, i, ')'):
        return None, i
    i += 1
    print(f"mul({x},{y})")
    return x*y, i


def parse_instructions(text:str):
    count = 0
    i = 0
    while i < len(text): 
        if text[i] == 'm':
            mul, i = parse_mul(text, i)
            if mul is not None:
                count += mul
        else:
            i += 1
    return count

def run(lines:list[str]) -> int:
    return sum([parse_instructions(line) for line in lines])

def main():
    args = sys.argv[1:]
    file_path = args[0]
    lines = fio.lines_from_file(file_path)
    print(run(lines))
 
if __name__ == '__main__':
    main()
