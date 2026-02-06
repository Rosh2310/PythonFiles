import time
import random

def interpolation_search(arr, target):
    low, high = 0, len(arr) - 1
    while low <= high and arr[low] <= target <= arr[high]:
        if low == high:
            if arr[low] == target:
                return low
            return -1
        pos = low + ((target - arr[low]) * (high - low)) // (arr[high] - arr[low])
        if pos >= len(arr):
            return -1
        if arr[pos] == target:
            return pos
        elif arr[pos] < target:
            low = pos + 1
        else:
            high = pos - 1
    return -1

# Generate data
n = 100000
arr = sorted(random.sample(range(1, n*10), n))
target = random.choice(arr)

print(f"Target: {target}")

# Time Interpolation Search
start = time.time()
index = interpolation_search(arr, target)
end = time.time()

print(f"Found at index: {index}")
print("Interpolation Search Time: {:.6f} seconds".format(end - start))
