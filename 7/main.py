rawLines = open("input.txt", "r").readlines()

lines = []

for line in rawLines:
    lines.append(line.strip())

lns = []

for lineID in range(len(lines)):
    x = []
    for position in range(len(lines[lineID])):
        x.append(lines[lineID][position])
    lns.append(x)
     
changes = 0
timelines = 0

for lineID in range(1, len(lns)):
    for position in range(len(lns[lineID])):
        me = lns[lineID][position]
        above = lns[lineID-1][position]
        if above == "S":
            lns[lineID][position] = "|"
            
        if me == "^":
            if above == "|":
                changes += 1
                if lns[lineID][position-1] != "|":
                    timelines += 1
                if lns[lineID][position+1] != "|":
                    timelines += 1
                lns[lineID][position-1] = "|"
                lns[lineID][position+1] = "|"
            continue
        
        if me == ".":
            if above == "|":
                lns[lineID][position] = "|"
                timelines += 1

# for line in lns:
#     x = ""
#     for c in line:
#         x += c

#     print(x)

print("Part1: ", changes)
print("Part2: ", "TBD")