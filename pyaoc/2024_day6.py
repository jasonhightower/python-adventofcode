import sys
from utils import fio, text

def find_guard(board:list[str]):
    for y, row in enumerate(board):
        x = row.find('^')
        if x != -1:
            return x, y, 0, -1
        x = row.find('v')
        if x != -1:
            return x, y, 0, 1 
        x = row.find('>')
        if x != -1:
            return x, y, 1, 0
        x = row.find('<')
        if x != -1:
            return x, y, -1, 0
    raise ValueError("Guard not found")

def rotate(gx, gy):
    if gx == 1:
        return 0, 1
    if gx == -1:
        return 0, -1
    if gy == 1:
        return -1, 0
    return 1, 0

def char_at(x, y, board):
    if x < 0 or y < 0:
        return None
    if x >= len(board[0]):
        return None
    if y >= len(board):
        return None
    return board[y][x]


def run(board:list[str]):
    gx, gy, gdirx, gdiry = find_guard(board)

    visited = set( f"{gx},{gy}" )

    count = 0
    while True:
        nx = gx + gdirx
        ny = gy + gdiry
        c = char_at(nx, ny, board)
        if c is None:
            return count
        if c == '#':
            gdirx, gdiry = rotate(gdirx, gdiry)
        else:
            gx = nx
            gy = ny
            key = f"{gx},{gy}"
            if key not in visited:
                visited.add(key)
                count += 1

def main():
    args = sys.argv[1:]
    file_path = args[0]
    lines = fio.lines_from_file(file_path)
    print(run(lines))
 
if __name__ == '__main__':
    main()
