import time
import random

def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

# Generate data
n = 100000
arr = sorted(random.sample(range(1, n*10), n))
target = random.choice(arr)

print(f"Target: {target}")

# Time Linear Search
start = time.time()
index = linear_search(arr, target)
end = time.time()

print(f"Found at index: {index}")
print("Linear Search Time: {:.6f} seconds".format(end - start))
