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

def is_infinite(x, y, dirx, diry, board):
    def key_func(x, y, dirx, diry):
        return f"{x},{y},{dirx},{diry}"

    visited = set(key_func(x,y,dirx,diry) )

    while True:
        nx = x + dirx
        ny = y + diry
        key = key_func(nx, ny, dirx, diry)
        if key in visited:
            return True
        c = char_at(nx, ny, board)
        if c is None:
            return False
        if c == '#':
            dirx, diry = rotate(dirx, diry)
        else:
            x = nx
            y = ny
            visited.add(key_func(x, y, dirx, diry))
    
def add_obstruction(x, y, board):
    board[y] = board[y][:x] + '#' + board[y][x + 1:]
    return board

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

    guard_chars = { '<', '>', '^', 'v' }

    def key_func(x, y):
        return f"{x},{y}"

    obstructions = set()
    visited = set(key_func(gx, gy))

    while True:
        nx = gx + gdirx
        ny = gy + gdiry
        c = char_at(nx, ny, board)
        if c is None:
            return len(obstructions) 
        if c == '#':
            gdirx, gdiry = rotate(gdirx, gdiry)
        elif c in guard_chars:
            # can't put an obstruction in the starting position
            gx = nx
            gy = ny
        else:
            key = key_func(nx, ny)
            if key not in visited:
                visited.add(key)
                # try adding an obstruction at nx, ny
                if key not in obstructions:
                    temp = board[ny]
                    board = add_obstruction(nx, ny, board)
                    if is_infinite(gx, gy, gdirx, gdiry, board):
                        obstructions.add(key)
                    # reset board
                    board[ny] = temp
            # continue moving as normal
            gx = nx
            gy = ny

def main():
    args = sys.argv[1:]
    file_path = args[0]
    lines = fio.lines_from_file(file_path)
    print(run(lines))
 
if __name__ == '__main__':
    main()
