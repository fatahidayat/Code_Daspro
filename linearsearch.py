# linear search implementation in Python
def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

# Example usage
array = [4, 2, 5, 1, 3]
target_value = 10
result = linear_search(array, target_value)

if result != -1:
    print(f"Element found at index: {result}")
else:
    print("Element not found in the array")