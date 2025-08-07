from typing import Tuple
import sys
from utils import fio, text

def parse_rules(lines:list[str]) -> Tuple[dict[int, list[int]], dict[int, list[int]], list[str]]:
    rules = {}
    fix_rules = {}
    for i, line in enumerate(lines):
        if line.strip() == '':
            return rules, fix_rules, lines[i+1:]

        rule = text.parse_numbers(line, '|')

        if not rule[0] in rules:
            rules[rule[0]] = list()
        if not rule[1] in fix_rules:
            fix_rules[rule[1]] = list() 

        rules[rule[0]].append(rule[1])
        fix_rules[rule[1]].append(rule[0])
    return rules, fix_rules, list()

def fix_update(update:list[int], rules:dict[int, list[int]]) -> list[int]:
    cp = update.copy()
    result = list()
    changed = False
    while len(cp) > 0:
        num = cp[0]
        if num in rules:
            for rule in rules[num]:
                index = cp.index(rule) if rule in cp else -1
                if index != -1:
                    result.append(rule)
                    del cp[index]
                    changed = True
        result.append(num)
        del cp[0]
    if changed:
        return fix_update(result, rules)
    return result


def update_is_valid(update:list[int], rules:dict[int, list[int]]) -> bool:
    for i in range(1, len(update)):
        num = update[i]
        if num in rules:
            for rule in rules[num]:
                if rule in update[:i]:
                    return False
    return True


def run(lines:list[str]):
    rules, fix_rules, lines  = parse_rules(lines)
    updates = [text.parse_numbers(line, ',') for line in lines]
    
    result = 0
    for update in updates:
        if not update_is_valid(update, rules):
            update = fix_update(update, fix_rules)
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
