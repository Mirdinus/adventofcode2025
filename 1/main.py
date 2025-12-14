rotations = open("input.txt", "r").readlines()

dial = 50

rotationsZero1 = 0 # part 1
rotationsZero2 = 0 # part 2

for rotation in rotations:
    rotation = rotation.strip()
    direction = rotation[0]
    number = int(rotation[1:])

    if direction == "R":
        for i in range(number):
            dial+=1
            if dial > 99:
                dial -= 100
            if dial == 0:
                rotationsZero2+=1
    
    if direction == "L":
        for i in range(number):
            dial-=1
            if dial < 0:
                dial += 100
            if dial == 0:
                rotationsZero2+=1

    if dial == 0:
        rotationsZero1+=1

print(dial, rotationsZero1, rotationsZero2)
print("Part1: ", rotationsZero1)
print("Part2: ", rotationsZero2)