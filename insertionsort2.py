list = [3, 2, 17, 1, 36, 99, 81, 14, 85, 84, 84, 24, 12, 17, 47, 90, 91, 89, 95, 14]

for i in range(1, len(list)):
    value = list[i]
    j = i -1
    while j >= 0:
        if list[j] > value:
            
