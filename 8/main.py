from itertools import combinations

# Read input
rawLines = open("input.txt", "r").readlines()

boxes = []
for line in rawLines:
    x, y, z = map(int, line.strip().split(","))
    boxes.append((x, y, z))

# Calculate Euclidean distance squared (no need for sqrt since we only compare)
def distance_squared(p1, p2):
    return (p1[0] - p2[0])**2 + (p1[1] - p2[1])**2 + (p1[2] - p2[2])**2

# Union-Find data structure
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.size = [1] * n
    
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # Path compression
        return self.parent[x]
    
    def union(self, x, y):
        px, py = self.find(x), self.find(y)
        if px == py:
            return False  # Already connected
        # Union by rank
        if self.rank[px] < self.rank[py]:
            px, py = py, px
        self.parent[py] = px
        self.size[px] += self.size[py]
        if self.rank[px] == self.rank[py]:
            self.rank[px] += 1
        return True
    
    def get_circuit_sizes(self):
        # Get sizes of all distinct circuits
        sizes = {}
        for i in range(len(self.parent)):
            root = self.find(i)
            if root not in sizes:
                sizes[root] = self.size[root]
        return sorted(sizes.values(), reverse=True)

# Precompute all pairwise distances
n = len(boxes)
print(f"Number of junction boxes: {n}")

distances = []
for i, j in combinations(range(n), 2):
    dist_sq = distance_squared(boxes[i], boxes[j])
    distances.append((dist_sq, i, j))

# Sort by distance
distances.sort()

print(f"Total pairs: {len(distances)}")

# Connect the 1000 closest pairs (or 10 for example verification)
uf = UnionFind(n)
connections_to_make = 10 if n == 20 else 1000  # Use 10 for example, 1000 for real input

for pair_index in range(min(connections_to_make, len(distances))):
    dist_sq, i, j = distances[pair_index]
    uf.union(i, j)  # Union regardless of whether they're already connected

print(f"Connections attempted: {min(connections_to_make, len(distances))}")

# Get the three largest circuit sizes
sizes = uf.get_circuit_sizes()
print(f"Circuit sizes (sorted): {sizes}")

# Multiply the three largest
if len(sizes) >= 3:
    result = sizes[0] * sizes[1] * sizes[2]
    print(f"Part 1 Answer: {sizes[0]} * {sizes[1]} * {sizes[2]} = {result}")
else:
    print(f"Less than 3 circuits, sizes: {sizes}")

# Part 2: Keep connecting until all in one circuit
# Find the last connection that merges two different circuits
uf2 = UnionFind(n)
last_merge_boxes = None

for pair_index in range(len(distances)):
    dist_sq, i, j = distances[pair_index]
    # Check if this union actually merges two different circuits
    if uf2.find(i) != uf2.find(j):
        last_merge_boxes = (boxes[i], boxes[j])
        uf2.union(i, j)
        # Check if we now have only one circuit
        if len(uf2.get_circuit_sizes()) == 1:
            break

if last_merge_boxes:
    x1, x2 = last_merge_boxes[0][0], last_merge_boxes[1][0]
    print(f"\nPart 2: Last connection was between {last_merge_boxes[0]} and {last_merge_boxes[1]}")
    print(f"Part 2 Answer: {x1} * {x2} = {x1 * x2}")