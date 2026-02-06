from collections import deque

cache = deque([], maxlen=3)  # Cache size = 3

# Simulate cache usage
cache.append("Page1")
cache.append("Page2")
cache.append("Page3")
print("Cache:", cache)

cache.append("Page4")  # Page1 gets removed
print("Cache after adding Page4:", cache)
