list_data = ["Blatter", "Jeff", "Ander", "Blatter", "Ander", True, 15, False, 0, 1]
ages = {24, 21, 15, 27, 21}
set_from_list = set((list_data))

# print(set_from_list)
# print("Blatter" in set_from_list)

set_from_list = set_from_list.union(ages)  # Same result as the line below
set_from_list = set_from_list | ages

set_from_list.add("Wado")
set_from_list.remove(0)

dif = set_from_list.difference(ages)
print("<-------  Different Elements  ------>")
print(dif, "\n")

set_from_list.difference_update(ages)
for data in set_from_list:
    print(data)


print(ages.issubset(set_from_list))  # True
