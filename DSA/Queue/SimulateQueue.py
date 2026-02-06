from collections import deque
import time

bank_queue = deque(["Customer1", "Customer2", "Customer3"])

while bank_queue:
    customer = bank_queue.popleft()
    print(f"Serving {customer}")
    time.sleep(1)  # Simulate time taken to serve
