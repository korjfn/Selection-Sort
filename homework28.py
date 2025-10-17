def selection_sort(myarray):
    n = len(myarray)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if myarray[j] < myarray[min_index]:
                min_index = j
        myarray[i], myarray[min_index] = myarray[min_index], myarray[i]


n = int(input("how many elements are in the array? "))

myarray = []
print("input the elements in order: ")
for i in range(n):
    element = int(input())
    myarray.append(element)


selection_sort(myarray)


print("Sorted array:", myarray)
 
