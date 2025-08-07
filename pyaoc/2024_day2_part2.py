import sys
from utils import fio, text

def inc_check(cur, next):
    diff = next - cur
    return diff >= 1 and diff <= 3

def dec_check(cur, next):
    diff = cur - next
    return diff >= 1 and diff <= 3

def get_check(report):
    if report[0] < report[1]:
        return inc_check
    return dec_check

def levels_are_safe(report, check):
    for i in range(0, len(report) - 1):
        if check(report[i], report[i + 1]) == False:
            return False 
    return True

def is_safe(report, dampen):
    check = get_check(report)
    if levels_are_safe(report, check):
        return True
    if dampen:
        for i in range(0, len(report)):
            report_copy = report.copy()
            del report_copy[i]
            if is_safe(report_copy, False):
                return True
    return False
    
def run(lines:list[str]) -> int:
    count = 0
    reports = [text.parse_numbers(line) for line in lines]
    for report in reports:
        if is_safe(report, True):
            count += 1
    return count

def main():
    args = sys.argv[1:]
    file_path = args[0]
    lines = fio.lines_from_file(file_path)
    print(run(lines))
 
if __name__ == '__main__':
    main()
