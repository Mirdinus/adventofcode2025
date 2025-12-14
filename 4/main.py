lines = open("input.txt", "r").readlines()

grid = []

for line in lines:
    l = []
    for c in line.strip():
        if c == '@':
            l.append(1)
        else:
            l.append(0)
    grid.append(l)

def withinBiounds(x,y):
    return x > -1 and y > -1 and x < len(grid) and y < len(grid[x])

def rollOver(grid):
    accessible = []
    for x in range(0, len(grid)):
        for y in range(0, len(grid[x])):
            if grid[x][y] == 1:
                rollsAround = -1 # including self
                for i in [-1,0,1]:
                    for j in [-1,0,1]:
                        if withinBiounds(x+i, y+j):
                            # print(f"{x},{y} = {x+i},{y+j} => {grid[x+i][y+j]}")
                            rollsAround += grid[x+i][y+j]
                # print(f"[{x},{y}] = {rollsAround}")
                if rollsAround < 4:
                    accessible.append([x,y])

    return accessible


rolled = rollOver(grid)
print("Part1: ", len(rolled))

noMoRolls = False
rolledTotal = len(rolled)
while not noMoRolls:
    for roll in rolled:
        print(f"Replacing {roll[0]},{roll[1]}")
        grid[roll[0]][roll[1]] = 0
    
    rolled = rollOver(grid)
    
    if len(rolled) == 0:
        noMoRolls = True
    
    rolledTotal += len(rolled)

print("Part2: ", rolledTotal)