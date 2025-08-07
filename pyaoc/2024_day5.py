from typing import Tuple
import sys
from utils import fio, text

def parse_rules(lines:list[str]) -> Tuple[dict[int, list[int]], list[str]]:
    rules = {}
    for i, line in enumerate(lines):
        if line.strip() == '':
            return rules, lines[i+1:]

        rule = text.parse_numbers(line, '|')

        if not rule[0] in rules:
            rules[rule[0]] = list()

        rules[rule[0]].append(rule[1])
    return rules, list()


def update_is_valid(update:list[int], rules:dict[int, list[int]]) -> bool:
    for i in range(1, len(update)):
        num = update[i]
        if num in rules:
            for rule in rules[num]:
                if rule in update[:i]:
                    return False
    return True


def run(lines:list[str]):
    rules, lines  = parse_rules(lines)
    updates = [text.parse_numbers(line, ',') for line in lines]
    
    result = 0
    for update in updates:
        if update_is_valid(update, rules):
            index = len(update) // 2 
            result += update[index]
    print(result)


def main():
    args = sys.argv[1:]
    file_path = args[0]
    lines = fio.lines_from_file(file_path)
    run(lines)
 
if __name__ == '__main__':
    main()
