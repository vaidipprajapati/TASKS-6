def max_subarray_sum(arr):
    max_current = max_global = arr[0]
    for x in arr[1:]:
        max_current = max(x, max_current + x)
        if max_current > max_global:
            max_global = max_current
    return max_global

# User input
arr = list(map(int, input("Enter numbers separated by space: ").split()))
print("Maximum Subarray Sum:", max_subarray_sum(arr))
