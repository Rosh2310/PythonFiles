# Simple Queue using list
queue = []

# Enqueue
queue.append(10)
queue.append(20)
queue.append(30)
print("Queue after enqueue:", queue)

# Dequeue
if queue:
    removed = queue.pop(0)  # pop from front
    print("Dequeued:", removed)
    print("Queue after dequeue:", queue)

# Front
if queue:
    print("Front element:", queue[0])

# isEmpty
print("Is queue empty?", len(queue) == 0)
