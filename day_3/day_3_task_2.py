with open("day_3/battery_shelf.txt", "r") as f:
    battery_shelf = f.read().splitlines()

total_sum = 0
for shelf in battery_shelf:
    index_digits = [-1]
    digits = []
    list_batteries = list(shelf)
    list_batteries = [int(x) for x in list_batteries]
    for i in range(12):
        list_batteries_truncated = list_batteries[:len(list_batteries)-(12-i)+1] #ignore last digit
        current_index = index_digits[-1]+1
        new_digit = max(list_batteries_truncated[current_index:]) #find max digit after last index
        digits.append(new_digit)
        index_digits.append(list_batteries.index(new_digit, current_index))
    total_sum += sum([digits[i]*10**(11-i) for i in range(12)])
print(total_sum)

