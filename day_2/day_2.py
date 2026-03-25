with open("day_2/ids.txt", "r") as f:
    ids = f.read().split(",")

def detect_double_numbers(ids:list):
    total_sum = 0
    for id in ids:
        result = id.split("-")
        left = result[0]
        right = result[1]
        for i in range(int(left), int(right)+1):
            if len(str(i))%2 == 1:
                continue
            else:
                str_i = str(i)
                left_half = str_i[:len(str_i)//2]
                right_half = str_i[len(str_i)//2:]
                if left_half == right_half:
                    total_sum += i
    return total_sum


print(detect_double_numbers(ids))