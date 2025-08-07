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

def parse_conditional(text:str, i):
    if expect_text(text, i, 'don\'t()'):
        print("don't()")
        return False
    if expect_text(text, i, 'do()'):
        print("do()")
        return True
    return None

def parse_mul(text:str, i):
    c = i
    if not expect_text(text, c, 'mul('):
        return None
    c += 4
    x, c = expect_digit(text, c, 3)
    if x is None:
        return None
    if not expect_text(text, c, ','):
        return None
    c += 1
    y, c = expect_digit(text, c, 3)
    if y is None:
        return None
    if not expect_text(text, c, ')'):
        return None
    c += 1
    print(f"mul({x},{y})")
    return x*y


def parse_instructions(lines:list[str]):
    count = 0
    enabled = True
    for text in lines:
        i = 0
        while i < len(text): 
            mul = parse_mul(text, i)
            if mul is not None:
                if enabled:
                    count += mul
            else: 
                cond = parse_conditional(text, i)
                if cond is not None:
                    enabled = cond
                    print(f" -- {enabled} : {count}")
            i += 1

    return count

def main():
    args = sys.argv[1:]
    file_path = args[0]
    lines = fio.lines_from_file(file_path)
    print(parse_instructions(lines))
 
if __name__ == '__main__':
    main()
