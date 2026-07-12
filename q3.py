list1 = list(map(int, input("Enter first list :").split()))
list2 = list(map(int, input("Enter second :").split()))

common = set(list1) & set(list2)

print("Number of common elements:", len(common))