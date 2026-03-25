with open("day_1/sequence.txt", "r") as f:
    sequence = f.read().split()

START = 50
pos = START
clicks_count = 0
for x in sequence:
    direction = x[0]
    distance = int(x[1:])
    first_hit = pos if direction == "L" else (100 - pos)%100
    if first_hit == 0:
        first_hit = 100 
    clicks_count += 0 if distance < first_hit else 1 + (distance - first_hit) // 100
    pos += distance if direction == "R" else -distance
    pos = pos % 100
print(clicks_count)
