from collections import deque

# Create a queue
queue = deque()

# Enqueue
queue.append(10)
queue.append(20)
queue.append(30)
print("Queue after enqueue:", queue)

# Dequeue
if queue:
    removed = queue.popleft()  # O(1) operation
    print("Dequeued:", removed)
    print("Queue after dequeue:", queue)

# Front
if queue:
    print("Front element:", queue[0])

# isEmpty
print("Is queue empty?", len(queue) == 0)
