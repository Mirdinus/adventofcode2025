rawLines = open("input.txt", "r").readlines()

lines = []

for line in rawLines:
    lines.append(line.split())

sums = 0

linesHeigh = len(lines)
linesWidth = len(lines[0])

for lineID in range(linesWidth):
    operand = lines[linesHeigh-1][lineID]
    s = 0
    if operand == '*':
        s = 1
    nums = []
    for record in range(linesHeigh-1):
        n = int(lines[record][lineID])
        nums.append(n)
        if operand == "+":
            s = s+n
        elif operand == "*":
            s = s*n

    print(s, operand, nums)
    sums += s

print("Part1: ", sums)
print("Part2: ", "Not gonna happen")