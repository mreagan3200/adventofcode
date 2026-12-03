from pathlib import Path

PROJECT_DIR = Path(__file__).parent
print(PROJECT_DIR)
input_file = PROJECT_DIR / 'input.txt'

# returns true if coordinate is row and column is contained in the grid and is a tree
def isValid(rows, cols, coord, grid):
    return coord[0] >= 0 and coord[1] >= 0 and coord[0] < rows and coord[1] < cols and grid[coord[0]][coord[1]] == '#'

# checks if grid contains a square with given slope (rise, run) and coordinate of top left corner
def checkSquare(rows, cols, grid, slope, coords):
    new_coord = coords
    for i in range(4):
        new_coord = (new_coord[0] + slope[0], new_coord[1] + slope[1])
        if not(isValid(rows, cols, new_coord, grid)):
            return False
        slope = (slope[1], -slope[0])
    return True

# returns how many squares there are with the given top left coordinate
def countAllSquares(rows, cols, grid, coords):
    squares = 0
    max_right = cols - coords[1]
    max_down = rows - coords[0]
    max_size = max(max_right, max_down)
    for r in range(0, max_down):
        for c in range(1, max_right):
            if r+c < max_size:
                if checkSquare(rows, cols, grid, (r, c), coords):
                    squares += 1
    return squares

def part1():
    grid = []
    with open(input_file, 'r') as input:
        for line in input:
            grid.append(list(line.strip('\n')))
    rows = len(grid)
    cols = len(grid[0])
    max_length = max(rows, cols)
    square_count = 0
    for r in range(rows):
        for c in range(cols):
            for size in range(1, max_length+1):
                if checkSquare(rows, cols, grid, (0, size), (r, c)):
                    square_count += 1
    return square_count

def part2():
    grid = []
    with open(input_file, 'r') as input:
        for line in input:
            grid.append(list(line.strip('\n')))
    rows = len(grid)
    cols = len(grid[0])
    square_count = 0
    for r in range(rows):
        for c in range(cols):
            square_count += countAllSquares(rows, cols, grid, (r, c))
    return square_count

if __name__ == '__main__':
    print(part1())
    print(part2())