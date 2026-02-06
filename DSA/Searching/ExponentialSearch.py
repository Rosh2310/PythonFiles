import time
import random

def binary_search(arr, target):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

def exponential_search(arr, target):
    if arr[0] == target:
        return 0
    i = 1
    while i < len(arr) and arr[i] <= target:
        i *= 2
    return binary_search(arr[:min(i, len(arr))], target)

# Generate data
n = 100000
arr = sorted(random.sample(range(1, n*10), n))
target = random.choice(arr)

print(f"Target: {target}")

# Time Exponential Search
start = time.time()
index = exponential_search(arr, target)
end = time.time()

print(f"Found at index: {index}")
print("Exponential Search Time: {:.6f} seconds".format(end - start))
