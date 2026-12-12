list1 = [1, 2, 3, 4, 5, 6]
list2 = [10, 11, 12, 13, 14, 15]

new_list = []

for i in list1:
    if i % 2 != 0:
        new_list.append(i)

for i in list2:
    if i % 2 == 0:
        new_list.append(i)

print("New list:", new_list)