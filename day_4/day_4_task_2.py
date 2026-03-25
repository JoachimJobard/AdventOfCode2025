import numpy as np


def main(warehouse: list[str]) -> int:
    warehouse_string = np.array([list(line) for line in warehouse], dtype="U1")
    warehouse = np.zeros_like(warehouse_string, dtype=int)
    warehouse[warehouse_string == "@"] = 1
    total_sum = 0
    padded_warehouse = np.pad(warehouse, pad_width=1, mode="constant", constant_values=0) #pad with zeros 
    removed_rolls = remove_paper_rolls(padded_warehouse)
    total_sum += removed_rolls
    while removed_rolls > 0: 
        removed_rolls = remove_paper_rolls(padded_warehouse)
        total_sum += removed_rolls
    print(padded_warehouse)
    return total_sum

def neighbours(array_padded:np.ndarray, i: int, j: int)-> np.ndarray:
    patch = array_padded[i-1:i+2, j-1:j+2]
    return np.delete(patch.flatten(), 4) #delete middle element

def remove_paper_rolls(warehouse: np.ndarray) -> int:
    positions = np.argwhere(warehouse == 1)
    removed_rolls = 0
    for position in positions:
        i = position[0]
        j = position[1]
        if (np.sum(neighbours(warehouse, i, j)) < 4):
            warehouse[i,j] = 0 #remove paper roll
            removed_rolls += 1 #could have made a convolution here (more efficient)
    return removed_rolls


if __name__ == "__main__":
    with open("day_4/warehouse.txt", "r") as f:
        warehouse = f.read().splitlines()
    print(main(warehouse))


