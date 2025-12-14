ids = open("input.txt", "r").readline()

ranges = ids.split(",")

invalidSum1 = 0
invalidSum2 = 0

def isInvalid(number):
    n = str(number)
    l = int(len(n)/2)

    return n[:l] == n[l:]

def isInvalid2(number):
    n = str(number)
    l = len(n)

    divisible = []
    for i in range(1,l):
        if l%i == 0:
            divisible.append(i)

    for divider in divisible:
        parts = []
        for i in range(int(l/divider)):
            parts.append(n[i*divider:((i*divider)+divider)])

        partsSimillar = True
        for part in parts[1:]:
            if part != parts[0]:
                partsSimillar = False

        if partsSimillar == True:
            return True
    
for r in ranges:
    insp = r.split("-")
    min = int(insp[0])
    max = int(insp[1])

    for id in range(min, max+1):
        if (isInvalid(id)):
            invalidSum1 += id

        if (isInvalid2(id)):
            invalidSum2 += id

print("Part1: ", invalidSum1)
print("Part2: ", invalidSum2)
