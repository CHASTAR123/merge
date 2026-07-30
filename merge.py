list = [3, 2, 17, 1, 36, 99, 81, 14, 85, 84, 84, 24, 12, 17, 47, 90, 91, 89, 95, 14]

def merge(list, low, mid, high):
    temp= []
    start1 = low
    start2 = mid + 1
    while start1 <= mid and start2 <= high:
        if list[start1] < list[start2]:
            temp.append(list[start1])
            start1 += 1
        else:
            temp.append(list[start2])
            start2 += 1
    while start1 <= mid:
        temp.append(list[start1])
        start1 += 1
    while start2 <= high:
        temp.append(list[start2])
        start2 += 1
    j = 0
    for i in range(low, high + 1):
        list[i]  = temp[j]
        j += 1


def divide(list, low, high):
    if low < high:
        mid = ( low+ high )//2
        divide(list,low, mid )
        divide(list, mid +1, high)
        merge(list , low, mid, high)
        
divide(list, 0, 19)
print(list)