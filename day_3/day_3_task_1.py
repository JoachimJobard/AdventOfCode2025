with open("day_3/battery_shelf.txt", "r") as f:
    battery_shelf = f.read().splitlines()

total_sum = 0
for shelf in battery_shelf:
    list_batteries = list(shelf)
    list_batteries = [int(x) for x in list_batteries] 
    list_batteries_truncated = list_batteries[:-1] #ignore last digit
    first_digit = max(list_batteries_truncated)
    index_first_digit = list_batteries.index(first_digit) #return first occurence
    second_digit = max(list_batteries[index_first_digit+1:])
    total_sum += first_digit*10 + second_digit
print(total_sum)

