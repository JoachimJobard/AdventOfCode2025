with open("day_1/sequence.txt", "r") as f:
    sequence = f.read().split()

START = 50
actual_pos = START
number_meet_0 = 0
for x in sequence:
    direction = x[0]
    distance = int(x[1:])
    if direction == "R":
        actual_pos += distance
    elif direction == "L":
        actual_pos -= distance
    
    actual_pos = actual_pos % 100
    if actual_pos == 0:
        number_meet_0 += 1
print(number_meet_0)

