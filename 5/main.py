lines = open("./input.txt", "r").readlines()

freshIngredienceRanges = []
readingIngredience = True

spoiled = 0
fresh = 0

usedRanges = []

for line in lines:
    if line == "\n":
        readingIngredience = False
        print("Reading of ranges finished")
        continue

    line = line.strip()

    if readingIngredience:
        m = line.split("-")

        freshIngredienceRanges.append([int(m[0]), int(m[1])])

    else:
        id = int(line)
        isFresh = False
        for r in freshIngredienceRanges:
            if id >= r[0] and id <= r[1]:
                isFresh = True
                if r not in usedRanges:
                    usedRanges.append(r)
                continue

        if isFresh:
            fresh += 1
        else:
            spoiled += 1
    

print("Part1: ", fresh)


l = list()


c = False
rngs = []


# while True:
#     c = False
#     for r in usedRanges:
#         for r1 in rngs:
#             if r[0] == r1[0] and r[1] == r1[1]:
#                 continue

#             if r[0] < r1[0] and r[1] < r1[1] and r[1] > r1[0]:
#                 print(r, r1)
#                 c = True

#             elif r[1] > r1[1] and r[0] > r1[0] and r[0] < r1[1]:
#                 print(r, r1)
#                 c = True

#             else:
#                 if r not in rngs:
#                     rngs.append(r)
#                     c = True

#     if not c:
#         print("end", rngs)
#         break
        

print("Part2: ", "TBD")