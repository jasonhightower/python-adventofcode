from typing import Tuple
import sys
from utils import fio, text
from pprint import pprint

def find_antenae(board:list[str]) -> dict[str,list[Tuple[int, int]]]:
    results = {}
    for y in range(len(board)):
        for x in range(len(board[y])):
            c = board[y][x]
            if c != '.' and c != '\n':
                if c not in results:
                    results[c] = list()
                results[c].append((x,y))
    return results

def key_func(x,y):
    return f"{x},{y}"

def calc_antinode(x, y, width, height):
    if x < 0 or y < 0 or x >= width or y >= height:
        print(f"dropping {x},{y}")
        return None
    return key_func(x,y)

# 278 is too high
def run(board:list[str]):
    height = len(board)
    width = len(board[0])
    antanae = find_antenae(board)

    antinodes = set()
    for _, values in antanae.items():
        for i in range(len(values)-1):
            for j in range(i+1, len(values)):
                difx = abs(values[i][0] - values[j][0])
                dify = abs(values[i][1] - values[j][1])

                iy, ix, jy, jx = -1, -1, -1, -1
                if values[i][1] < values[j][1]:
                    # i is less than j
                    iy = values[i][1] - dify
                    jy = values[j][1] + dify
                else:
                    iy = values[i][1] + dify
                    jy = values[j][1] - dify
                if values[i][0] < values[j][0]:
                    ix = values[i][0] - difx
                    jx = values[j][0] + difx
                else:
                    ix = values[i][0] + difx
                    jx = values[j][0] - difx
                
                antinode = calc_antinode(ix, iy, width, height)
                if antinode is not None and not antinode in antinodes:
                    antinodes.add(antinode)
                antinode = calc_antinode(jx, jy, width, height)
                if antinode is not None and not antinode in antinodes:
                    antinodes.add(antinode)


    return len(antinodes)

def main():
    args = sys.argv[1:]
    file_path = args[0]
    lines = fio.lines_from_file(file_path)
    result = run(lines)
    if result >= 278:
        print(f"{result} is too high")
    else:
        print(result)
 
if __name__ == '__main__':
    main()
