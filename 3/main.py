banks = open("input.txt", "r").readlines()

banksSum1 = 0
banksSum2 = 0

for bank in banks:
    bank = bank.strip()
    m = 0

    for battID in range(len(bank)):
        b = bank[battID]
        for subb in bank[battID+1:]:
            v = int(f"{b}{subb}")
            if v > m:
                m = v

    banksSum1 += m

for bank in banks:
    bank = bank.strip()
    m = ""

    for battID in range(len(bank)):
        b = bank[battID]
        m = f"{b}"


print("Part1: ", banksSum1)
print("Part2: ", "TBD")