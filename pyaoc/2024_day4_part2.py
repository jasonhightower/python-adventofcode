import sys
from utils import fio

def matches(x, y, dirx, diry, board:list[str], word:str):
    for i in range(len(word)):
        if char_at(x, y, board) != word[i]:
            return False
        x += dirx
        y += diry
    return True

def char_at(x, y, board:list[str]):
    if x < 0 or y < 0:
        return None
    if x >= len(board[0]):
        return None
    if y >= len(board):
        return None
    return board[y][x]

def count_words_at(x, y, board:list[str], word:str) -> int:
    count = 0
    for dirx in range(-1, 2):
        for diry in range(-1, 2):
            if matches(x, y, dirx, diry, board, word):
                count += 1
    return count

def is_x_mas(x, y, board:list[str]) -> bool:
    if matches(x - 1, y - 1, 1, 1, board, 'MAS') or matches(x - 1, y - 1, 1, 1, board, 'SAM'):
        if matches(x - 1, y + 1, 1, -1, board, 'MAS') or matches(x - 1, y + 1, 1, -1, board, 'SAM'):
            return True
    return False

def count_xmas(board:list[str]):
    count = 0
    width = len(board[0])
    height = len(board)
    for x in range(1, width - 1):
        for y in range(1, height - 1):
            if is_x_mas(x, y, board):
                count += 1
    return count


def run(lines:list[str]):
    print(count_xmas(board=lines))

def main():
    args = sys.argv[1:]
    file_path = args[0]
    lines = fio.lines_from_file(file_path)
    run(lines)
 
if __name__ == '__main__':
    main()
