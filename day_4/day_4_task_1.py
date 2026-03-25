import numpy as np

with open("day_4/warehouse.txt", "r") as f:
    warehouse = f.read().splitlines()

def neighbours(array_padded:np.ndarray, i: int, j: int)-> np.ndarray:
    patch = array_padded[i-1:i+2, j-1:j+2]
    return np.delete(patch.flatten(), 4) #delete middle element

warehouse_string = np.array([list(line) for line in warehouse], dtype="U1")
warehouse = np.zeros_like(warehouse_string, dtype=int)
warehouse[warehouse_string == "@"] = 1
total_sum = 0
padded_warehouse = np.pad(warehouse, pad_width=1, mode="constant", constant_values=0) #pad with zeros to avoid out of bounds
positions = np.argwhere(warehouse == 1)
positions = positions + 1 #add 1 to account for padding
for position in positions:
    i = position[0]
    j = position[1]
    total_sum += (np.sum(neighbours(padded_warehouse, i, j)) < 4)
print(total_sum)


