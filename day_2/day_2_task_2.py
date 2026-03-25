with open("day_2/ids.txt", "r") as f:
    ids = f.read().split(",")

def detect_double_numbers(ids:list):
    total_sum = 0
    for id in ids:
        result = id.split("-")
        left = result[0]
        right = result[1]
        for i in range(int(left), int(right)+1):
            for k in range(2, len(str(i))+1):
                if len(str(i))%k != 0: #length is not divisible by k so ignore
                    continue
                else:
                    str_i = str(i)
                    parts = split_k_parts(str_i, k)
                    if len(set(parts)) == 1: #all parts are the same
                        total_sum += i
                        break # no need to check for bigger k
    return total_sum

def split_k_parts(s:str, k:int):
    part_length = len(s) // k
    parts = [s[i:i+part_length] for i in range(0, len(s), part_length)]
    return parts
print(detect_double_numbers(ids))