def selectionSort(arr):
    n = len(arr)  

    if n <= 1:
        return 
    for i in range(n - 1): 
        min_index = i  

       
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        
        arr[i], arr[min_index] = arr[min_index], arr[i]


arr = [12, 25, 11, 22, 5]
selectionSort(arr)
print(arr)




















