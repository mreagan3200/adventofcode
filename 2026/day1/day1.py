from pathlib import Path
import heapq

PROJECT_DIR = Path(__file__).parent
print(PROJECT_DIR)
input_file = PROJECT_DIR / 'input.txt'

def part1():
    with open(input_file, 'r') as input:
        id = input.readline()
        count = {}
        # count occurances of each ID number
        while id != '':
            id = int(id)
            if id in count:
                count[id] += 1
            else:
                count[id] = 1
            id = input.readline()
        # add to max heap
        pq = []
        for id, count in count.items():
            heapq.heappush_max(pq, (count, id))
        result = 1
        # loop through top 3 occurances and multiply ID numbers
        for _ in range(3):
            result *= heapq.heappop_max(pq)[1]
    return result

def part2():
    with open(input_file, 'r') as input:
        id = input.readline()
        count = {}
        # count occurances of each ID number
        while id != '':
            id = int(id)
            if id in count:
                count[id] += 1
            else:
                count[id] = 1
            id = input.readline()
        # add to min heap
        pq = []
        for id, count in count.items():
            heapq.heappush(pq, (count, id))
        result = 1
        # loop through top 3 occurances and multiply ID numbers
        for _ in range(3):
            result *= heapq.heappop(pq)[1]
    return result
    
if __name__ == '__main__':
    print(part1())
    print(part2())