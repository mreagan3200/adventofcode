from pathlib import Path

PROJECT_DIR = Path(__file__).parent
print(PROJECT_DIR)
input_file = PROJECT_DIR / 'input.txt'

def part1():
    order = 'roygbv'
    distance = 0
    position = 0
    with open(input_file, 'r') as input:
        program = input.readline()
        for c in program:
            d = order.find(c)
            diff = d - position
            if diff > 0:
                distance += diff
            else:
                distance += 6+diff
            position = d
    return distance

def part2():
    order = 'roygbv'
    distance = 0
    position = 0
    count = dict()
    with open(input_file, 'r') as input:
        program = input.readline()
        # count how many occurances of each color
        for c in program:
            if c in count:
                count[c] += 1
            else:
                count[c] = 1
    while len(count) > 0:
        max_dist = 0
        color = None
        # find the furthest away color
        for k, _ in count.items():
            d = order.find(k)
            diff = d - position
            if diff <= 0:
                diff += 6
            if diff > max_dist:
                max_dist = diff
                color = k
        # travel to that color the maximum amount of times for maximum distance
        distance += max_dist + 6*(count[color]-1)
        position = order.find(color)
        count.pop(color)
    return distance

if __name__ == '__main__':
    print(part1())
    print(part2())