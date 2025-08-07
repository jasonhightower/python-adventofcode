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

def count_words(board:list[str], word:str):
    count = 0
    width = len(board[0])
    height = len(board)
    for x in range(width):
        for y in range(height):
            count += count_words_at(x, y, board, word)
    return count


def run(lines:list[str]):
    print(count_words(board=lines, word="XMAS"))

def main():
    args = sys.argv[1:]
    file_path = args[0]
    lines = fio.lines_from_file(file_path)
    run(lines)
 
if __name__ == '__main__':
    main()
