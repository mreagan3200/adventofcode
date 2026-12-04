from pathlib import Path

PROJECT_DIR = Path(__file__).parent
input_file = PROJECT_DIR / 'input.txt'

# tests if given instruction produces the correct barcode
# returns length of barcode if it is correct, -1 if failure
def testInstruction(barcode, instruction):
    length = len(instruction)
    for idx in range(len(barcode)):
        b = barcode[idx]
        i = instruction[idx%length]
        if i == '?':
            # if instruction is '?' and barcode isn't, forces the instruction to the output
            if b != '?':
                instruction = instruction[:idx%length] + b + instruction[idx%length+1:]
        else:
            # if instruction and barcode don't match give length as -1 (error)
            if b != i and b != '?':
                return -1
    return length

# tests all subsequences of the barcode to find shortest sequence
def getShortestSequence(barcode):
    for i in range(len(barcode)-1):
        substring = barcode[0:i+1]
        result = testInstruction(barcode, substring)
        if result > -1:
            return result
    return len(barcode)

def part1():
    barcodes = []
    total = 0
    with open(input_file, 'r') as input:
        for line in input:
            barcodes.append(line.strip('\n'))
    for b in barcodes:
        total += getShortestSequence(b)
    return total

def part2():
    barcode = ''
    with open(input_file, 'r') as input:
        for line in input:
            barcode += line.strip('\n')
    return getShortestSequence(barcode)

if __name__ == '__main__':
    print(part1())
    print(part2())