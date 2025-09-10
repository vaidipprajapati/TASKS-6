def find_median(arr1, arr2):
    merged = sorted(arr1 + arr2)
    n = len(merged)
    if n % 2 == 1:
        return merged[n//2]
    else:
        return (merged[n//2 - 1] + merged[n//2]) / 2

# User input
arr1 = list(map(int, input("Enter first sorted array: ").split()))
arr2 = list(map(int, input("Enter second sorted array: ").split()))

print("Median:", find_median(arr1, arr2))
