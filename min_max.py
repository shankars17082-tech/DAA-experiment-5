def find_min_max(arr, low, high):

    # Only one element
    if low == high:
        return arr[low], arr[low]

    # Two elements
    if high == low + 1:
        if arr[low] < arr[high]:
            return arr[low], arr[high]
        else:
            return arr[high], arr[low]

    # Divide
    mid = (low + high) // 2

    min1, max1 = find_min_max(arr, low, mid)
    min2, max2 = find_min_max(arr, mid + 1, high)

    # Conquer
    minimum = min(min1, min2)
    maximum = max(max1, max2)

    return minimum, maximum


# Driver Code
arr = [45, 12, 78, 3, 56, 89, 21, 67, 9]

minimum, maximum = find_min_max(arr, 0, len(arr) - 1)

print("Array:", arr)
print("Minimum Element =", minimum)
print("Maximum Element =", maximum)
