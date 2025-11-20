def binarysearch(arr, carinilai):
    indexLow, indexHigh = 0, len(arr) - 1

    while indexLow <= indexHigh:
        middle = (indexLow + indexHigh) // 2
        middleValue = arr[middle]

        if middleValue == carinilai:
            return middle
        elif middleValue < carinilai:
            indexLow = middle + 1
        else:
            indexHigh = middle - 1
    return -1

# Example usage
sorted_array = [5, 3, 2, 7, 10, 8, 4]
target_value = 10
result = binarysearch(sorted_array, target_value)

if result != -1:
    print(f"Element found at index: {result}")
else:
    print("Element not found in the array")
   

