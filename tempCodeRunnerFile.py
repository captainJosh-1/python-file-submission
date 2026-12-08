
        quick_sort(arr, start, j)
    if i < end:
        quick_sort(arr, i, end)


arr = eval(input("Enter the elements: "))
print("Unsorted array:", arr)
quick_sort(arr, 0, len(arr) - 1)
print("Sorted array:", arr)